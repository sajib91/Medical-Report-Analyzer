import React, { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { reportService } from '../services/api'
import toast from 'react-hot-toast'

export default function Reports() {
  const [reports, setReports] = useState([])
  const [isLoading, setIsLoading] = useState(true)

  useEffect(() => {
    fetchReports()
  }, [])

  const fetchReports = async () => {
    try {
      setIsLoading(true)
      const response = await reportService.getUserReports(1) // TODO: Get user ID from auth
      setReports(response.data.reports)
    } catch (error) {
      toast.error('Failed to load reports')
    } finally {
      setIsLoading(false)
    }
  }

  const handleDelete = async (reportId) => {
    if (!window.confirm('Are you sure you want to delete this report?')) return

    try {
      await reportService.deleteReport(reportId)
      setReports(reports.filter((r) => r.id !== reportId))
      toast.success('Report deleted successfully')
    } catch (error) {
      toast.error('Failed to delete report')
    }
  }

  const getStatusColor = (status) => {
    const colors = {
      completed: 'text-green-600 bg-green-50',
      processing: 'text-blue-600 bg-blue-50',
      pending: 'text-yellow-600 bg-yellow-50',
      failed: 'text-red-600 bg-red-50',
    }
    return colors[status] || colors.pending
  }

  const getCategoryColor = (category) => {
    const colors = {
      normal: 'text-green-600 bg-green-50',
      mild: 'text-blue-600 bg-blue-50',
      moderate: 'text-yellow-600 bg-yellow-50',
      severe: 'text-orange-600 bg-orange-50',
      critical: 'text-red-600 bg-red-50',
    }
    return colors[category] || colors.normal
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-blue-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        {/* Header */}
        <div className="flex justify-between items-center mb-12">
          <div>
            <h1 className="text-4xl font-bold text-slate-900 mb-2">Medical Reports</h1>
            <p className="text-lg text-slate-600">View and manage your analyzed reports</p>
          </div>
          <Link to="/upload" className="btn-primary">
            Upload New Report
          </Link>
        </div>

        {isLoading ? (
          <div className="text-center py-12">
            <div className="inline-block animate-spin text-4xl">📄</div>
          </div>
        ) : reports.length > 0 ? (
          <div className="space-y-4">
            {reports.map((report, index) => (
              <div
                key={report.id}
                className="card p-6 hover:shadow-lg transition-all"
              >
                <div className="flex items-center justify-between gap-6 flex-col md:flex-row">
                  <div className="flex items-start gap-4 flex-1 w-full">
                    <div className="p-3 bg-blue-100 rounded-lg text-xl">📄</div>
                    <div className="flex-1 min-w-0">
                      <h3 className="text-lg font-semibold text-slate-900 truncate">
                        {report.file_name}
                      </h3>
                      <div className="flex items-center gap-4 mt-2 flex-wrap">
                        <span className={`px-3 py-1 rounded-full text-xs font-semibold ${getStatusColor(report.status)}`}>
                          {report.status}
                        </span>
                        {report.health_category && (
                          <span className={`px-3 py-1 rounded-full text-xs font-semibold ${getCategoryColor(report.health_category)}`}>
                            {report.health_category}
                          </span>
                        )}
                        {report.confidence_score && (
                          <span className="px-3 py-1 bg-slate-100 text-slate-700 rounded-full text-xs font-semibold">
                            {report.confidence_score.toFixed(1)}% confidence
                          </span>
                        )}
                      </div>
                      <p className="text-sm text-slate-600 mt-2">
                        Uploaded on {new Date(report.created_at).toLocaleDateString()}
                      </p>
                    </div>
                  </div>

                  <div className="flex gap-3 w-full md:w-auto">
                    <Link
                      to={`/report/${report.id}`}
                      className="flex-1 md:flex-none flex items-center justify-center gap-2 px-4 py-2 bg-blue-50 text-blue-600 rounded-lg hover:bg-blue-100 transition-all font-medium"
                    >
                      👁️ View
                    </Link>
                    <button
                      onClick={() => handleDelete(report.id)}
                      className="flex-1 md:flex-none flex items-center justify-center gap-2 px-4 py-2 bg-red-50 text-red-600 rounded-lg hover:bg-red-100 transition-all font-medium"
                    >
                      🗑️ Delete
                    </button>
                  </div>
                </div>
              </div>
            ))}
          </div>
        ) : (
          <div className="card p-12 text-center">
            <div className="text-6xl mx-auto mb-6">📄</div>
            <h2 className="text-2xl font-bold text-slate-900 mb-2">No Reports Found</h2>
            <p className="text-slate-600 mb-6">You haven't uploaded any medical reports yet</p>
            <Link to="/upload" className="btn-primary inline-block">
              Upload Your First Report
            </Link>
          </div>
        )}
      </div>
    </div>
  )
}
