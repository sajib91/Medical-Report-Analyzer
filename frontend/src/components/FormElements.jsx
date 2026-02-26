import React from 'react'

export const FileUpload = ({ onFileSelect, isLoading }) => {
  const [dragActive, setDragActive] = React.useState(false)

  const handleDrag = (e) => {
    e.preventDefault()
    e.stopPropagation()
    setDragActive(e.type.includes('enter') || e.type.includes('over'))
  }

  const handleDrop = (e) => {
    e.preventDefault()
    e.stopPropagation()
    setDragActive(false)

    const files = e.dataTransfer.files
    if (files[0]) {
      onFileSelect(files[0])
    }
  }

  const handleChange = (e) => {
    if (e.target.files[0]) {
      onFileSelect(e.target.files[0])
    }
  }

  return (
    <div
      className={`relative card p-12 text-center cursor-pointer transition-all opacity-100 scale-100 ${
        dragActive ? 'bg-blue-50 border-blue-300' : 'bg-white'
      }`}
      onDragEnter={handleDrag}
      onDragLeave={handleDrag}
      onDragOver={handleDrag}
      onDrop={handleDrop}
    >
      <input
        type="file"
        onChange={handleChange}
        accept=".txt,.pdf,.jpg,.jpeg,.png,.dcm"
        disabled={isLoading}
        className="absolute inset-0 w-full h-full opacity-0 cursor-pointer"
      />

      <div className="flex flex-col items-center gap-4">
        {isLoading ? (
          <>
            <div className="w-12 h-12 text-blue-600 text-3xl animate-spin">⟳</div>
            <div>
              <p className="text-lg font-semibold text-slate-900">Processing your report...</p>
              <p className="text-sm text-slate-600 mt-2">This may take a few moments</p>
            </div>
          </>
        ) : (
          <>
            <div className="w-12 h-12 text-blue-600 text-3xl">📤</div>
            <div>
              <p className="text-lg font-semibold text-slate-900">
                Drag and drop your medical report
              </p>
              <p className="text-sm text-slate-600 mt-2">
                or click to select (TXT, PDF, JPG, PNG, DICOM)
              </p>
            </div>
          </>
        )}
      </div>
    </div>
  )
}

export const Alert = ({ type = 'info', title, message, onClose }) => {
  const icons = {
    success: '✅',
    error: '❌',
    warning: '⚠️',
    info: 'ℹ️',
  }

  const colors = {
    success: 'bg-green-50 text-green-800 border-green-200',
    error: 'bg-red-50 text-red-800 border-red-200',
    warning: 'bg-yellow-50 text-yellow-800 border-yellow-200',
    info: 'bg-blue-50 text-blue-800 border-blue-200',
  }

  return (
    <div
      className={`card border flex items-start gap-3 p-4 opacity-100 ${colors[type]}`}
    >
      <span className="flex-shrink-0 mt-0.5 text-lg">{icons[type]}</span>
      <div className="flex-1">
        {title && <p className="font-semibold">{title}</p>}
        {message && <p className="text-sm mt-1">{message}</p>}
      </div>
      {onClose && (
        <button onClick={onClose} className="flex-shrink-0 hover:opacity-70">
          ✕
        </button>
      )}
    </div>
  )
}

export const LoadingSpinner = () => (
  <div className="inline-block animate-spin text-2xl text-blue-600">
    ⟳
  </div>
)
