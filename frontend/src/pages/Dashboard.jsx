import React, { useEffect, useState } from 'react'
import { reportService } from '../services/api'
import toast from 'react-hot-toast'

export default function Dashboard() {
  const [dashboardData, setDashboardData] = useState({ totalReports: 0, reports: [], report: null })
  const [isLoading, setIsLoading] = useState(true)

  useEffect(() => {
    fetchDashboardData()
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [])

  const fetchDashboardData = async () => {
    setIsLoading(true)
    try {
      const response = await reportService.getUserReports(1)
      const total = response?.data?.total || 0
      const reports = response?.data?.reports || []
      setDashboardData({ totalReports: total, reports, report: reports[0] || null })
    } catch (err) {
      console.error('dashboard fetch error', err)
      toast.error('Failed to load dashboard data: ' + (err.message || 'Unknown error'))
      setDashboardData({ totalReports: 0, reports: [], report: null })
    } finally {
      setIsLoading(false)
    }
  }

  if (isLoading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-slate-50 to-blue-50">
        <div className="text-center">
          <div className="animate-spin text-4xl mb-4">❤️</div>
          <p className="text-slate-600">Loading dashboard...</p>
        </div>
      </div>
    )
  }

  const report = dashboardData.report
  const reports = dashboardData.reports || []

  const numericMetricsFromReports = (reportsList) => {
    const map = {}
    reportsList.forEach(r => {
      const km = r.key_metrics || {}
      Object.entries(km).forEach(([k, v]) => {
        if (typeof v === 'number') {
          map[k] = map[k] || []
          map[k].push(v)
        }
      })
    })
    return map
  }

  const calcStats = (arr) => {
    if (!arr || arr.length === 0) return null
    const n = arr.length
    const sum = arr.reduce((a,b) => a + b, 0)
    const mean = sum / n
    const sorted = [...arr].sort((a,b)=>a-b)
    const median = (sorted[Math.floor((n-1)/2)] + sorted[Math.ceil((n-1)/2)])/2
    const min = sorted[0]
    const max = sorted[sorted.length-1]
    const variance = arr.reduce((a,b)=> a + Math.pow(b-mean,2),0)/n
    const std = Math.sqrt(variance)
    return { mean, median, min, max, std, count: n }
  }

  const aggregatedMetrics = React.useMemo(() => {
    const nm = numericMetricsFromReports(reports)
    const out = {}
    Object.entries(nm).forEach(([k, arr]) => {
      out[k] = calcStats(arr)
    })
    return out
  }, [reports])

  const formatCategoryLabel = (cat) => {
    if (!cat) return 'Unknown'
    const key = String(cat).toLowerCase()
    return key.split('_').map(w => w[0]?.toUpperCase() + w.slice(1)).join(' ')
  }

  const normalizedCategory = (report && report.health_category) ? String(report.health_category).toLowerCase() : null

  const statusBadge = (cat) => {
    const c = String(cat || '').toLowerCase()
    switch (c) {
      case 'normal': return 'bg-green-100 text-green-800'
      case 'mild': return 'bg-yellow-100 text-yellow-800'
      case 'moderate': return 'bg-orange-100 text-orange-800'
      case 'severe': return 'bg-red-100 text-red-800'
      case 'critical': return 'bg-red-800 text-white'
      default: return 'bg-slate-100 text-slate-800'
    }
  }

  const assessments = report?.analysis?.statistical_summary?.metric_assessments || null

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-blue-50 py-12">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <h1 className="text-4xl font-bold text-slate-900 mb-8">Health Dashboard</h1>

        {report ? (
          <div className="space-y-8">
            <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
              <div className="card p-6">
                <p className="text-sm text-slate-600 mb-2">Health Status</p>
                <div className="flex items-center gap-3">
                  <p className="text-2xl font-bold text-slate-900">{formatCategoryLabel(normalizedCategory)}</p>
                  <span className={`px-3 py-1 rounded text-sm font-semibold ${statusBadge(normalizedCategory)}`}>
                    {formatCategoryLabel(normalizedCategory)}
                  </span>
                </div>
              </div>

              <div className="card p-6">
                <p className="text-sm text-slate-600 mb-2">Total Reports</p>
                <p className="text-4xl font-bold text-blue-600">{dashboardData.totalReports}</p>
              </div>

              <div className="card p-6 flex items-center gap-4">
                <div>
                  <p className="text-sm text-slate-600 mb-2">Reports Analyzed</p>
                  <p className="text-4xl font-bold text-blue-600">{dashboardData.totalReports}</p>
                </div>
              </div>

              <div className="card p-6">
                <p className="text-sm text-slate-600 mb-2">Status</p>
                <span className="inline-block px-3 py-1 bg-slate-100 text-slate-800 rounded text-sm font-semibold">{report.status}</span>
              </div>
            </div>

            {report.key_metrics && (
              <div className="card p-8">
                <h2 className="text-2xl font-bold text-slate-900 mb-6">Key Metrics & Trends</h2>
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                  {Object.entries(aggregatedMetrics).map(([k, stats]) => (
                    <div key={k} className="bg-slate-50 p-4 rounded-lg">
                      <p className="text-xs text-slate-600 font-semibold mb-2">{k.replace(/_/g, ' ')}</p>
                      <p className="text-lg font-bold text-blue-600">Mean: {stats.mean.toFixed(1)}</p>
                      <p className="text-sm text-slate-600">Min: {stats.min.toFixed(1)} • Max: {stats.max.toFixed(1)} • SD: {stats.std.toFixed(1)}</p>
                      <div className="w-full h-12 mt-3">
                        {/* simple sparkline */}
                        <svg viewBox="0 0 100 20" preserveAspectRatio="none" className="w-full h-12">
                          {(() => {
                            const arr = (reports.map(r => (r.key_metrics && typeof r.key_metrics[k] === 'number' ? r.key_metrics[k] : null)).filter(x=>x!==null))
                            if (arr.length === 0) return null
                            const min = Math.min(...arr), max = Math.max(...arr)
                            return arr.map((val, i) => {
                              const x = (i/(arr.length-1 || 1))*100
                              const y = max===min ? 10 : 10 + (1 - (val - min)/(max-min))*8
                              return <circle key={i} cx={x} cy={y} r="1.2" fill="#2563eb" />
                            })
                          })()}
                        </svg>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {report.analysis_summary && (
              <div className="card p-8">
                <h2 className="text-2xl font-bold text-slate-900 mb-4">Analysis Summary</h2>
                <p className="text-slate-700">{report.analysis_summary}</p>
              </div>
            )}

            {report.recommendations && report.recommendations.length > 0 && (
              <div className="card p-8">
                <h2 className="text-2xl font-bold text-slate-900 mb-4">Recommendations</h2>
                <div className="space-y-3">
                  {report.recommendations.map((r, i) => (
                    <div key={i} className="flex gap-3 p-3 bg-blue-50 rounded">
                      <span>💡</span>
                      <p className="text-slate-700">{r}</p>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>
        ) : (
          <div className="card p-12 text-center">
            <p className="text-xl text-slate-600 mb-4">No reports yet</p>
            <a href="/upload" className="btn-primary inline-block">Upload Report</a>
          </div>
        )}
      </div>
    </div>
  )
}

