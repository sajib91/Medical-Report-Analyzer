import React from 'react'
import { motion } from 'framer-motion'
import { Bar, Line, Pie } from 'react-chartjs-2'
import Chart from 'chart.js/auto'

export const HistogramChart = ({ data, label = 'Health Metrics Distribution' }) => {
  const chartData = {
    labels: data?.labels || [],
    datasets: [
      {
        label: label,
        data: data?.values || [],
        backgroundColor: [
          'rgba(14, 165, 233, 0.8)',
          'rgba(34, 197, 94, 0.8)',
          'rgba(250, 204, 21, 0.8)',
          'rgba(239, 68, 68, 0.8)',
        ],
        borderColor: ['rgb(14, 165, 233)', 'rgb(34, 197, 94)', 'rgb(250, 204, 21)', 'rgb(239, 68, 68)'],
        borderWidth: 2,
        borderRadius: 8,
      },
    ],
  }

  const options = {
    responsive: true,
    maintainAspectRatio: true,
    plugins: {
      legend: {
        display: true,
        position: 'top',
      },
    },
    scales: {
      y: {
        beginAtZero: true,
      },
    },
  }

  return (
    <motion.div
      className="card p-6"
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
    >
      <h3 className="text-lg font-semibold text-slate-900 mb-4">{label}</h3>
      <Bar data={chartData} options={options} />
    </motion.div>
  )
}

export const TrendChart = ({ data, label = 'Health Metrics Trend' }) => {
  const chartData = {
    labels: data?.labels || [],
    datasets: [
      {
        label: label,
        data: data?.values || [],
        borderColor: 'rgb(14, 165, 233)',
        backgroundColor: 'rgba(14, 165, 233, 0.1)',
        borderWidth: 3,
        fill: true,
        tension: 0.4,
        pointRadius: 5,
        pointBackgroundColor: 'rgb(14, 165, 233)',
        pointBorderColor: '#fff',
        pointBorderWidth: 2,
      },
    ],
  }

  const options = {
    responsive: true,
    maintainAspectRatio: true,
    plugins: {
      legend: {
        display: true,
      },
    },
    scales: {
      y: {
        beginAtZero: true,
      },
    },
  }

  return (
    <motion.div
      className="card p-6"
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
    >
      <h3 className="text-lg font-semibold text-slate-900 mb-4">{label}</h3>
      <Line data={chartData} options={options} />
    </motion.div>
  )
}

export const HealthCategoryPie = ({ data }) => {
  const chartData = {
    labels: ['Normal', 'Mild', 'Moderate', 'Severe', 'Critical'],
    datasets: [
      {
        data: data || [0, 0, 0, 0, 0],
        backgroundColor: [
          'rgba(34, 197, 94, 0.8)',
          'rgba(59, 130, 246, 0.8)',
          'rgba(250, 204, 21, 0.8)',
          'rgba(249, 115, 22, 0.8)',
          'rgba(239, 68, 68, 0.8)',
        ],
        borderColor: ['#22c55e', '#3b82f6', '#facc15', '#f97316', '#ef4444'],
        borderWidth: 2,
      },
    ],
  }

  const options = {
    responsive: true,
    maintainAspectRatio: true,
    plugins: {
      legend: {
        position: 'right',
      },
    },
  }

  return (
    <motion.div
      className="card p-6"
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
    >
      <h3 className="text-lg font-semibold text-slate-900 mb-4">Health Distribution</h3>
      <div style={{ maxHeight: '300px' }}>
        <Pie data={chartData} options={options} />
      </div>
    </motion.div>
  )
}
