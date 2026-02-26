import React, { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import toast from 'react-hot-toast'
import { FileUpload, Alert } from '../components'
import { reportService } from '../services/api'

export default function Upload() {
  const [isLoading, setIsLoading] = useState(false)
  const [file, setFile] = useState(null)
  const [patientInfo, setPatientInfo] = useState({
    name: '',
    age: '',
    gender: 'other',
  })
  const navigate = useNavigate()

  const handleFileSelect = (selectedFile) => {
    if (selectedFile.size > 52428800) {
      toast.error('File size must be less than 50MB')
      return
    }
    setFile(selectedFile)
  }

  const handleUpload = async (e) => {
    e.preventDefault()

    if (!file) {
      toast.error('Please select a file')
      return
    }

    setIsLoading(true)

    try {
      const formData = new FormData()
      formData.append('file', file)
      formData.append('user_id', 1) // TODO: Get from auth
      formData.append('patient_name', patientInfo.name)
      formData.append('patient_age', patientInfo.age)
      formData.append('patient_gender', patientInfo.gender)

      const response = await reportService.uploadReport(formData)
      toast.success('Report uploaded and analyzed successfully!')
      navigate(`/report/${response.data.id}`)
    } catch (error) {
      toast.error(error.response?.data?.detail || 'Failed to upload report')
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-blue-50 py-12">
      <div className="max-w-2xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="mb-12">
          <h1 className="text-4xl font-bold text-slate-900 mb-4">Upload Medical Report</h1>
          <p className="text-lg text-slate-600">
            Upload your medical report for AI-powered analysis. We support TXT, PDF, JPG, PNG, and DICOM formats.
          </p>
        </div>

        <form onSubmit={handleUpload} className="space-y-8">
          {/* File Upload */}
          <FileUpload onFileSelect={handleFileSelect} isLoading={isLoading} />

          {file && (
            <div className="card p-6 bg-blue-50">
              <p className="text-sm text-slate-600 mb-2">Selected file:</p>
              <p className="text-lg font-semibold text-blue-600">{file.name}</p>
              <p className="text-sm text-slate-600 mt-1">
                Size: {(file.size / 1024 / 1024).toFixed(2)} MB
              </p>
            </div>
          )}

          {/* Patient Information */}
          <div className="card p-8">
            <h2 className="text-2xl font-bold text-slate-900 mb-6">Patient Information (Optional)</h2>

            <div className="space-y-6">
              <div>
                <label className="block text-sm font-medium text-slate-700 mb-2">
                  Full Name
                </label>
                <input
                  type="text"
                  className="input-field"
                  placeholder="John Doe"
                  value={patientInfo.name}
                  onChange={(e) => setPatientInfo({ ...patientInfo, name: e.target.value })}
                  disabled={isLoading}
                />
              </div>

              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div>
                  <label className="block text-sm font-medium text-slate-700 mb-2">
                    Age
                  </label>
                  <input
                    type="number"
                    className="input-field"
                    placeholder="30"
                    min="1"
                    max="150"
                    value={patientInfo.age}
                    onChange={(e) => setPatientInfo({ ...patientInfo, age: e.target.value })}
                    disabled={isLoading}
                  />
                </div>

                <div>
                  <label className="block text-sm font-medium text-slate-700 mb-2">
                    Gender
                  </label>
                  <select
                    className="input-field"
                    value={patientInfo.gender}
                    onChange={(e) => setPatientInfo({ ...patientInfo, gender: e.target.value })}
                    disabled={isLoading}
                  >
                    <option value="male">Male</option>
                    <option value="female">Female</option>
                    <option value="other">Other</option>
                  </select>
                </div>
              </div>
            </div>
          </div>

          {/* Submit Button */}
          <div className="flex gap-4">
            <button
              type="submit"
              disabled={!file || isLoading}
              className="flex-1 btn-primary disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {isLoading ? 'Analyzing...' : 'Analyze Report'}
            </button>
            <button
              type="button"
              onClick={() => navigate('/')}
              className="btn-secondary"
            >
              Cancel
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}
