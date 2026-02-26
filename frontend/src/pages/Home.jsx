import React from 'react'
import { Link } from 'react-router-dom'

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 via-blue-50 to-slate-100">
      {/* Hero Section */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20 md:py-32">
        <div className="text-center mb-12">
          <div className="inline-block mb-6 px-4 py-2 bg-blue-100 rounded-full">
            <span className="text-blue-600 font-semibold text-sm">
              ✨ AI-Powered Medical Analysis
            </span>
          </div>

          <h1 className="text-5xl md:text-7xl font-bold text-slate-900 mb-6 leading-tight">
            Your Medical Reports,{' '}
            <span className="bg-gradient-to-r from-blue-600 to-blue-700 bg-clip-text text-transparent">
              Analyzed Instantly
            </span>
          </h1>

          <p className="text-xl text-slate-600 mb-8 max-w-2xl mx-auto">
            Upload your medical reports and let our advanced AI analyze them in seconds.
            Get detailed health assessments, statistical analysis, and personalized recommendations.
          </p>

          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <Link to="/upload" className="btn-primary flex items-center justify-center">
              Get Started →
            </Link>
            <button className="btn-secondary">Learn More</button>
          </div>
        </div>

        {/* Feature Preview */}
        <div className="mt-20 rounded-2xl overflow-hidden shadow-2xl border border-slate-200">
          <div className="bg-gradient-to-br from-blue-600 to-blue-700 h-96 flex items-center justify-center">
            <div className="text-center">
              <div className="w-32 h-32 text-white opacity-20 mx-auto mb-4 text-6xl">❤️</div>
              <p className="text-white text-lg">Interactive Dashboard Preview</p>
            </div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-20 bg-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <h2 className="text-4xl font-bold text-slate-900 mb-4">Powerful Features</h2>
            <p className="text-xl text-slate-600">Everything you need for comprehensive health analysis</p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            <FeatureCard
              title="Advanced AI"
              description="Advanced AI analyzes report and extracts key metrics"
            />
            <FeatureCard
              title="Detailed Analytics"
              description="Get comprehensive statistical analysis and visualizations"
            />
            <FeatureCard
              title="Health Insights"
              description="Personalized recommendations based on your health metrics"
            />
          </div>
        </div>
      </section>

      {/* How It Works */}
      <section className="py-20 bg-slate-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <h2 className="text-4xl font-bold text-slate-900 mb-4">How It Works</h2>
            <p className="text-xl text-slate-600">Three simple steps to better health insights</p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <StepCard step={1} title="Upload Report" description="Simply upload your medical report in PDF, JPG, or PNG format" />
            <StepCard step={2} title="AI Analysis" description="Our advanced AI analyzes your report and extracts key metrics" />
            <StepCard step={3} title="Get Insights" description="Receive detailed analysis, statistics, and personalized recommendations" />
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="py-20 bg-gradient-to-r from-blue-600 to-blue-700">
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
          <h2 className="text-4xl font-bold text-white mb-6">Ready to Analyze Your Reports?</h2>
          <p className="text-blue-100 text-lg mb-8">
            Join thousands of users who trust MediReport for their health analysis
          </p>
          <Link to="/upload" className="inline-block px-8 py-4 bg-white text-blue-600 rounded-lg font-bold hover:shadow-lg transition-all">
            Start Free Analysis →
          </Link>
        </div>
      </section>
    </div>
  )
}

const FeatureCard = ({ title, description }) => {
  const icons = {
    'Advanced AI': '🤖',
    'Detailed Analytics': '📈',
    'Health Insights': '❤️',
  }
  const emoji = icons[title] || '✨'

  return (
    <div className="card p-6 text-center hover:shadow-lg transition-all">
      <div className="w-16 h-16 bg-blue-100 rounded-full flex items-center justify-center mx-auto mb-4 text-2xl">
        {emoji}
      </div>
      <h3 className="text-xl font-bold text-slate-900 mb-2">{title}</h3>
      <p className="text-slate-600">{description}</p>
    </div>
  )
}

const StepCard = ({ step, title, description }) => (
  <div className="text-center">
    <div className="w-16 h-16 bg-gradient-to-br from-blue-600 to-blue-700 rounded-full flex items-center justify-center mx-auto mb-6">
      <span className="text-3xl font-bold text-white">{step}</span>
    </div>
    <h3 className="text-2xl font-bold text-slate-900 mb-2">{title}</h3>
    <p className="text-slate-600">{description}</p>
  </div>
)
