import React from 'react'
import { Link, useLocation } from 'react-router-dom'

export const Navbar = ({ user, onLogout }) => {
  const [isOpen, setIsOpen] = React.useState(false)
  const location = useLocation()

  const isActive = (path) => location.pathname === path

  return (
    <nav className="bg-white border-b border-slate-200 sticky top-0 z-50 shadow-sm">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center h-16">
          {/* Logo */}
          <Link to="/" className="flex items-center gap-2">
            <div className="p-2 bg-blue-600 rounded-lg">
              <span className="text-white font-bold">❤️</span>
            </div>
            <span className="font-bold text-lg text-slate-900">MediReport</span>
          </Link>

          {/* Desktop Menu */}
          <div className="hidden md:flex items-center gap-6">
            <Link 
              to="/" 
              className={`font-medium transition-colors ${isActive('/') ? 'text-blue-600' : 'text-slate-600 hover:text-slate-900'}`}
            >
              Home
            </Link>
            <Link 
              to="/upload" 
              className={`font-medium transition-colors ${isActive('/upload') ? 'text-blue-600' : 'text-slate-600 hover:text-slate-900'}`}
            >
              Upload
            </Link>
            <Link 
              to="/dashboard" 
              className={`font-medium transition-colors ${isActive('/dashboard') ? 'text-blue-600' : 'text-slate-600 hover:text-slate-900'}`}
            >
              Dashboard
            </Link>
            <Link 
              to="/reports" 
              className={`font-medium transition-colors ${isActive('/reports') ? 'text-blue-600' : 'text-slate-600 hover:text-slate-900'}`}
            >
              Reports
            </Link>
          </div>

          {/* User Section */}
          <div className="hidden md:flex items-center gap-4">
            {user ? (
              <>
                <span className="text-sm text-slate-600">Welcome, {user.username}</span>
                <button className="btn-secondary" onClick={onLogout}>
                  Logout
                </button>
              </>
            ) : (
              <Link to="/" className="btn-primary">
                Home
              </Link>
            )}
          </div>

          {/* Mobile Menu Button */}
          <button className="md:hidden" onClick={() => setIsOpen(!isOpen)}>
            {isOpen ? '✕' : '☰'}
          </button>
        </div>

        {/* Mobile Menu */}
        {isOpen && (
          <div className="md:hidden border-t border-slate-200 bg-white">
            <div className="px-4 py-4 space-y-2">
              <Link 
                to="/" 
                className="block py-2 text-slate-600 hover:text-slate-900 font-medium"
                onClick={() => setIsOpen(false)}
              >
                Home
              </Link>
              <Link 
                to="/upload" 
                className="block py-2 text-slate-600 hover:text-slate-900 font-medium"
                onClick={() => setIsOpen(false)}
              >
                Upload
              </Link>
              <Link 
                to="/dashboard" 
                className="block py-2 text-slate-600 hover:text-slate-900 font-medium"
                onClick={() => setIsOpen(false)}
              >
                Dashboard
              </Link>
              <Link 
                to="/reports" 
                className="block py-2 text-slate-600 hover:text-slate-900 font-medium"
                onClick={() => setIsOpen(false)}
              >
                Reports
              </Link>
            </div>
          </div>
        )}
      </div>
    </nav>
  )
}

export const Footer = () => {
  return (
    <footer className="bg-slate-900 text-slate-300 py-12">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-8 mb-8">
          <div>
            <h3 className="text-white font-bold mb-4">MediReport</h3>
            <p className="text-sm text-slate-400">
              AI-powered medical report analysis system
            </p>
          </div>
          <div>
            <h4 className="text-white font-semibold mb-4">Product</h4>
            <ul className="space-y-2 text-sm">
              <li><Link to="/" className="hover:text-white transition-colors">Home</Link></li>
              <li><Link to="/upload" className="hover:text-white transition-colors">Upload</Link></li>
              <li><Link to="/dashboard" className="hover:text-white transition-colors">Dashboard</Link></li>
            </ul>
          </div>
          <div>
            <h4 className="text-white font-semibold mb-4">Company</h4>
            <ul className="space-y-2 text-sm">
              <li><a href="#about" className="hover:text-white transition-colors">About</a></li>
              <li><a href="#contact" className="hover:text-white transition-colors">Contact</a></li>
            </ul>
          </div>
          <div>
            <h4 className="text-white font-semibold mb-4">Legal</h4>
            <ul className="space-y-2 text-sm">
              <li><a href="#privacy" className="hover:text-white transition-colors">Privacy</a></li>
              <li><a href="#terms" className="hover:text-white transition-colors">Terms</a></li>
            </ul>
          </div>
        </div>
        
        <div className="border-t border-slate-700 pt-8">
          <p className="text-center text-sm text-slate-400">
            © 2024 Medical Report Analyzer. All rights reserved.
          </p>
        </div>
      </div>
    </footer>
  )
}
