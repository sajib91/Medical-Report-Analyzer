import React, { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import toast from 'react-hot-toast'
import { reportService } from '../services/api'

export default function ReportDetail() {
  const { reportId } = useParams()
  const navigate = useNavigate()
  const [report, setReport] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const fetchReport = async () => {
      try {
        const response = await reportService.getReport(reportId)
        setReport(response.data)
        setLoading(false)
      } catch (error) {
        toast.error('Failed to load report')
        setLoading(false)
      }
    }

    fetchReport()
  }, [reportId])

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-slate-50 to-blue-50 py-12">
        <div className="max-w-4xl mx-auto px-4">
          <div className="text-center">
            <p className="text-lg text-slate-600">Loading report...</p>
          </div>
        </div>
      </div>
    )
  }

  if (!report) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-slate-50 to-blue-50 py-12">
        <div className="max-w-4xl mx-auto px-4">
          <div className="text-center">
            <p className="text-lg text-red-600">Report not found</p>
            <button
              onClick={() => navigate('/reports')}
              className="btn-primary mt-4"
            >
              Back to Reports
            </button>
          </div>
        </div>
      </div>
    )
  }

  const getCategoryColor = (category) => {
    const colors = {
      normal: 'bg-green-50 border-green-200 text-green-800',
      mild: 'bg-yellow-50 border-yellow-200 text-yellow-800',
      moderate: 'bg-orange-50 border-orange-200 text-orange-800',
      severe: 'bg-red-50 border-red-200 text-red-800',
      critical: 'bg-red-100 border-red-300 text-red-900',
    }
    return colors[category?.toLowerCase()] || colors.normal
  }

  const getCategoryEmoji = (category) => {
    const emojis = {
      normal: '✅',
      mild: '⚠️',
      moderate: '⚠️ ⚠️',
      severe: '🚨',
      critical: '🚨 🚨',
    }
    return emojis[category?.toLowerCase()] || '❓'
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-blue-50 py-12">
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Header */}
        <div className="mb-8">
          <button
            onClick={() => navigate('/reports')}
            className="text-blue-600 hover:text-blue-800 mb-4"
          >
            ← Back to Reports
          </button>
          <h1 className="text-4xl font-bold text-slate-900 mb-2">Report Analysis</h1>
          <p className="text-slate-600">Medical Report ID: {report.id}</p>
        </div>

        {/* Patient Information */}
        <div className="card p-8 mb-6">
          <h2 className="text-2xl font-bold text-slate-900 mb-6">Patient Information</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div>
              <p className="text-sm text-slate-600">File Name</p>
              <p className="text-lg font-semibold text-slate-900">{report.file_name}</p>
            </div>
            <div>
              <p className="text-sm text-slate-600">Upload Date</p>
              <p className="text-lg font-semibold text-slate-900">
                {new Date(report.created_at).toLocaleDateString()}
              </p>
            </div>
            <div>
              <p className="text-sm text-slate-600">File Type</p>
              <p className="text-lg font-semibold text-slate-900">{report.file_type?.toUpperCase()}</p>
            </div>
            <div>
              <p className="text-sm text-slate-600">File Size</p>
              <p className="text-lg font-semibold text-slate-900">
                {(report.file_size / 1024).toFixed(2)} KB
              </p>
            </div>
          </div>
        </div>

        {/* Health Status */}
        <div className={`card p-8 mb-6 border-l-4 ${getCategoryColor(report.health_category)}`}>
          <div className="flex items-start justify-between">
            <div>
              <h2 className="text-2xl font-bold mb-2">Health Status</h2>
              <p className="text-lg font-semibold mb-4">
                {getCategoryEmoji(report.health_category)} {report.health_category?.toUpperCase() || 'UNKNOWN'}
              </p>
              <p className="text-sm opacity-75">{report.health_condition}</p>
            </div>
            <div className="text-right">
              {/* Confidence removed per request */}
              <p className="text-xs text-slate-600 mb-1">Report Status</p>
              <p className="text-3xl font-bold text-blue-600">{report.status?.toUpperCase()}</p>
            </div>
          </div>
        </div>

        {/* Analysis Summary */}
        {report.analysis_summary && (
          <div className="card p-8 mb-6">
            <h2 className="text-2xl font-bold text-slate-900 mb-4">Analysis Summary</h2>
            <p className="text-slate-700 leading-relaxed">{report.analysis_summary}</p>
          </div>
        )}

        {/* Key Metrics with per-metric assessment */}
        {report.analysis?.statistical_summary?.metric_assessments && (
          <div className="card p-8 mb-6">
            <h2 className="text-2xl font-bold text-slate-900 mb-6">Key Metrics & Assessment</h2>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {Object.entries(report.analysis.statistical_summary.metric_assessments).map(([metric, a]) => (
                <div key={metric} className="bg-slate-50 p-4 rounded-lg">
                  <p className="text-xs text-slate-600 font-semibold uppercase">{metric.replace(/_/g, ' ')}</p>
                  <p className="text-2xl font-bold text-blue-600 mt-2">{a.value}{a.unit ? ` ${a.unit}` : ''}</p>
                  <p className="text-sm text-slate-600 mt-1">Status: {a.status}</p>
                  <div className="w-full bg-slate-200 rounded h-2 mt-3">
                    <div className={`h-2 rounded ${a.severity_score >= 3 ? 'bg-red-500' : a.severity_score >= 2 ? 'bg-orange-400' : 'bg-green-500'}`} style={{ width: `${Math.min(100, (a.severity_score/4)*100)}%` }} />
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Recommendations */}
        {report.recommendations && report.recommendations.length > 0 && (
          <div className="card p-8 mb-6">
            <h2 className="text-2xl font-bold text-slate-900 mb-6">Recommendations</h2>
            <div className="space-y-3">
              {report.recommendations.map((rec, idx) => (
                <div key={idx} className="flex gap-3 p-4 bg-blue-50 rounded-lg">
                  <span className="text-xl">💡</span>
                  <p className="text-slate-700">{rec}</p>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Extracted Text */}
        {report.extracted_text && (
          <div className="card p-8">
            <h2 className="text-2xl font-bold text-slate-900 mb-4">Original Report Text</h2>
            <div className="bg-slate-50 p-4 rounded-lg max-h-96 overflow-y-auto">
              <pre className="text-sm text-slate-700 whitespace-pre-wrap font-mono">
                {report.extracted_text.substring(0, 1000)}
                {report.extracted_text.length > 1000 && '...'}
              </pre>
            </div>
          </div>
        )}

        {/* Action Buttons */}
        <div className="mt-8 flex gap-4">
          <button
            onClick={() => navigate('/upload')}
            className="btn-primary flex-1 md:flex-none"
          >
            Upload Another Report
          </button>
          <button
            onClick={() => navigate('/reports')}
            className="btn-secondary flex-1 md:flex-none"
          >
            View All Reports
          </button>
        </div>
      </div>
    </div>
  )
}
