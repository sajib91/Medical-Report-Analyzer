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
          <Link to="/" className="flex items-center gap-2 group">
            <div className="p-2 bg-gradient-to-br from-blue-600 to-blue-700 rounded-lg group-hover:shadow-lg transition-all">
              <span className="text-xl text-white">❤️</span>
            </div>
            <span className="font-bold text-lg text-slate-900">MediReport</span>
          </Link>

          {/* Desktop Menu */}
          <div className="hidden md:flex items-center gap-1">
            <NavLink href="/" active={isActive('/')}>
              Home
            </NavLink>
            <NavLink href="/reports" active={isActive('/reports')}>
              Reports
            </NavLink>
          </div>

          {/* Upload Button */}
          <div className="hidden md:flex items-center gap-4">
            <Link to="/upload" className="btn-primary">
              Upload Report
            </Link>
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
              <MobileNavLink href="/" active={isActive('/')}>
                Home
              </MobileNavLink>
              <MobileNavLink href="/reports" active={isActive('/reports')}>
                Reports
              </MobileNavLink>
              {user && (
                <button
                  className="w-full btn-secondary mt-4"
                  onClick={() => {
                    onLogout()
                    setIsOpen(false)
                  }}
                >
                  Logout
                </button>
              )}
            </div>
          </div>
        )}
      </div>
    </nav>
  )
}

const NavLink = ({ href, active, children }) => (
  <Link
    to={href}
    className={`flex items-center gap-2 px-4 py-2 rounded-lg transition-all ${
      active
        ? 'bg-blue-50 text-blue-600 font-semibold'
        : 'text-slate-600 hover:bg-slate-50'
    }`}
  >
    {children}
  </Link>
)

const MobileNavLink = ({ href, active, children }) => (
  <Link
    to={href}
    className={`block px-4 py-3 rounded-lg transition-all ${
      active
        ? 'bg-blue-50 text-blue-600 font-semibold'
        : 'text-slate-600 hover:bg-slate-50'
    }`}
  >
    {children}
  </Link>
)

export const Footer = () => (
  <footer className="bg-slate-900 text-white mt-20 py-12">
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div className="text-center">
        <div className="flex items-center justify-center gap-2 mb-6">
          <span className="text-3xl">❤️</span>
          <span className="font-bold text-2xl">MediReport</span>
        </div>
        <div className="space-y-4 text-slate-300">
          <div>
            <h3 className="font-semibold text-white mb-2">Contact Details</h3>
            <p className="text-sm"><strong>Name:</strong> Md. Khayrul Islam Sajib</p>
            <p className="text-sm"><strong>Email:</strong> <a href="mailto:bsse1552@iit.du.ac.bd" className="hover:text-white underline">bsse1552@iit.du.ac.bd</a></p>
            <p className="text-sm"><strong>WhatsApp:</strong> <a href="https://wa.me/8801824534933" className="hover:text-white underline">+8801824534933</a></p>
            <p className="text-sm"><strong>Program:</strong> Software Engineering, University of Dhaka</p>
          </div>
        </div>
      </div>
      <div className="border-t border-slate-700 mt-8 pt-8 text-center text-slate-400 text-sm">
        <p>&copy; 2024 MediReport - AI-Powered Medical Report Analysis. All rights reserved.</p>
      </div>
    </div>
  </footer>
)
