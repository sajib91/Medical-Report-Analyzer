import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import { Toaster } from 'react-hot-toast'
import { Navbar, Footer } from './components'
import Home from './pages/Home'
import Upload from './pages/Upload'
import Reports from './pages/Reports'
import ReportDetail from './pages/ReportDetail'
import { useState } from 'react'

function App() {
  const [user, setUser] = useState(null)

  const handleLogout = () => {
    setUser(null)
    localStorage.removeItem('token')
  }

  return (
    <Router>
      <div className="flex flex-col min-h-screen">
        <Navbar user={user} onLogout={handleLogout} />
        
        <main className="flex-grow bg-slate-50">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/upload" element={<Upload />} />
            <Route path="/reports" element={<Reports />} />
            <Route path="/report/:reportId" element={<ReportDetail />} />
          </Routes>
        </main>

        <Footer />
        <Toaster position="bottom-right" />
      </div>
    </Router>
  )
}

export default App
