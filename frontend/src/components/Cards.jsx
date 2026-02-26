import React from 'react'
import { motion } from 'framer-motion'
import { CheckCircle, AlertCircle, Heart, TrendingUp } from 'lucide-react'

export const HealthStatus = ({ category, confidence }) => {
  const categoryColors = {
    normal: { color: 'text-green-600', bg: 'bg-green-50', icon: CheckCircle },
    mild: { color: 'text-blue-600', bg: 'bg-blue-50', icon: TrendingUp },
    moderate: { color: 'text-yellow-600', bg: 'bg-yellow-50', icon: AlertCircle },
    severe: { color: 'text-orange-600', bg: 'bg-orange-50', icon: AlertCircle },
    critical: { color: 'text-red-600', bg: 'bg-red-50', icon: Heart },
  }

  const { color, bg, icon: Icon } = categoryColors[category] || categoryColors.normal

  return (
    <motion.div
      className={`card p-6 ${bg}`}
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
    >
      <div className="flex items-center gap-4">
        <div className={`p-3 rounded-full ${bg}`}>
          <Icon className={`${color} w-8 h-8`} />
        </div>
        <div className="flex-1">
          <p className="text-sm text-slate-600">Health Status</p>
          <p className={`text-2xl font-bold ${color} capitalize`}>{category}</p>
          <p className="text-xs text-slate-500">Confidence: {confidence?.toFixed(2)}%</p>
        </div>
      </div>
    </motion.div>
  )
}

export const MetricCard = ({ label, value, unit, status }) => {
  const statusColors = {
    normal: 'text-green-600 bg-green-50',
    high: 'text-red-600 bg-red-50',
    low: 'text-blue-600 bg-blue-50',
    warning: 'text-yellow-600 bg-yellow-50',
  }

  return (
    <motion.div
      className="card p-4 hover:shadow-md"
      initial={{ opacity: 0, scale: 0.9 }}
      animate={{ opacity: 1, scale: 1 }}
    >
      <p className="text-sm text-slate-600 mb-2">{label}</p>
      <div className="flex items-end justify-between">
        <div>
          <p className="text-3xl font-bold text-slate-900">
            {typeof value === 'number' ? value.toFixed(1) : value}
          </p>
          {unit && <p className="text-xs text-slate-500 mt-1">{unit}</p>}
        </div>
        {status && (
          <span className={`px-3 py-1 rounded-full text-xs font-semibold ${statusColors[status]}`}>
            {status}
          </span>
        )}
      </div>
    </motion.div>
  )
}

export const RecommendationCard = ({ title, description, icon: Icon, priority }) => {
  const priorityColors = {
    high: 'border-l-4 border-red-500 bg-red-50',
    medium: 'border-l-4 border-yellow-500 bg-yellow-50',
    low: 'border-l-4 border-green-500 bg-green-50',
  }

  return (
    <motion.div
      className={`card p-4 ${priorityColors[priority] || priorityColors.low}`}
      initial={{ opacity: 0, x: -20 }}
      animate={{ opacity: 1, x: 0 }}
    >
      <div className="flex gap-3">
        {Icon && <Icon className="w-5 h-5 mt-1 flex-shrink-0" />}
        <div className="flex-1">
          <p className="font-semibold text-slate-900">{title}</p>
          <p className="text-sm text-slate-600 mt-1">{description}</p>
        </div>
      </div>
    </motion.div>
  )
}

export const StatisticBox = ({ label, value, change, trend }) => {
  return (
    <motion.div
      className="card p-6"
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
    >
      <p className="text-sm text-slate-600 mb-3">{label}</p>
      <div className="flex items-end justify-between">
        <div>
          <p className="text-4xl font-bold text-slate-900">{value}</p>
          {change && (
            <p className={`text-xs mt-2 ${trend === 'up' ? 'text-red-600' : 'text-green-600'}`}>
              {trend === 'up' ? '↑' : '↓'} {change}% vs last report
            </p>
          )}
        </div>
      </div>
    </motion.div>
  )
}
