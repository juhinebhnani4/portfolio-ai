import Link from 'next/link'

export default function Home() {
  return (
    <div className="min-h-screen flex flex-col">
      {/* Navigation Header */}
      <header className="bg-white shadow-sm sticky top-0 z-50">
        <nav className="container mx-auto px-4 py-4 flex items-center justify-between">
          <div className="flex items-center">
            <span className="text-2xl font-bold text-indigo-600">Career AI Platform</span>
          </div>
          <div className="hidden md:flex space-x-6">
            <Link href="/" className="text-gray-700 hover:text-indigo-600 transition">
              Home
            </Link>
            <Link href="/portfolio" className="text-gray-700 hover:text-indigo-600 transition">
              Portfolio Builder
            </Link>
            <span className="text-gray-400 cursor-not-allowed">Mock Interviewer</span>
            <span className="text-gray-400 cursor-not-allowed">Resume Optimizer</span>
          </div>
        </nav>
      </header>

      {/* Main Content */}
      <main className="flex-grow">
        {/* Hero Section */}
        <section className="bg-gradient-to-r from-indigo-600 to-blue-700 text-white py-20 md:py-32">
          <div className="container mx-auto px-4 text-center">
            <h1 className="text-4xl md:text-5xl lg:text-6xl font-bold mb-6">
              Career AI Platform
            </h1>
            <p className="text-xl md:text-2xl mb-4 max-w-3xl mx-auto">
              Accelerate your career with AI-powered tools for job seekers
            </p>
            <p className="text-lg md:text-xl text-indigo-100 max-w-2xl mx-auto">
              Transform your resume into stunning portfolios, practice interviews with AI,
              and optimize your applications for success
            </p>
          </div>
        </section>

        {/* Feature Cards Section */}
        <section className="py-16 md:py-24 bg-gray-50">
          <div className="container mx-auto px-4">
            <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-6 md:gap-8 max-w-7xl mx-auto">

              {/* Portfolio Builder Card */}
              <div className="bg-white rounded-lg shadow-lg hover:shadow-xl transition-shadow p-8 flex flex-col">
                <div className="text-5xl mb-4">📁</div>
                <h3 className="text-2xl font-semibold text-gray-900 mb-3">
                  Portfolio Builder
                </h3>
                <p className="text-gray-600 mb-6 flex-grow">
                  Transform your resume into a stunning portfolio website in seconds
                </p>
                <Link
                  href="/portfolio"
                  className="inline-block text-center bg-indigo-600 text-white px-6 py-3 rounded-lg font-medium hover:bg-indigo-700 transition-colors"
                >
                  Try It Now
                </Link>
              </div>

              {/* Mock Interviewer Card */}
              <div className="bg-white rounded-lg shadow-lg p-8 flex flex-col relative opacity-75">
                <div className="absolute top-4 right-4">
                  <span className="bg-yellow-100 text-yellow-800 text-xs font-semibold px-3 py-1 rounded-full">
                    Coming Soon
                  </span>
                </div>
                <div className="text-5xl mb-4">💬</div>
                <h3 className="text-2xl font-semibold text-gray-900 mb-3">
                  Mock Interviewer
                </h3>
                <p className="text-gray-600 mb-6 flex-grow">
                  Practice interviews with AI and get real-time feedback
                </p>
                <button
                  disabled
                  className="inline-block text-center bg-gray-300 text-gray-500 px-6 py-3 rounded-lg font-medium cursor-not-allowed"
                >
                  Coming Soon
                </button>
              </div>

              {/* Resume Optimizer Card */}
              <div className="bg-white rounded-lg shadow-lg p-8 flex flex-col relative opacity-75">
                <div className="absolute top-4 right-4">
                  <span className="bg-yellow-100 text-yellow-800 text-xs font-semibold px-3 py-1 rounded-full">
                    Coming Soon
                  </span>
                </div>
                <div className="text-5xl mb-4">✅</div>
                <h3 className="text-2xl font-semibold text-gray-900 mb-3">
                  Resume Optimizer
                </h3>
                <p className="text-gray-600 mb-6 flex-grow">
                  Get ATS-friendly suggestions to improve your resume
                </p>
                <button
                  disabled
                  className="inline-block text-center bg-gray-300 text-gray-500 px-6 py-3 rounded-lg font-medium cursor-not-allowed"
                >
                  Coming Soon
                </button>
              </div>

            </div>
          </div>
        </section>
      </main>

      {/* Footer */}
      <footer className="bg-gray-800 text-white py-8">
        <div className="container mx-auto px-4 text-center">
          <p className="text-sm md:text-base">
            Built for [Hackathon Name] - Powered by Claude AI
          </p>
        </div>
      </footer>
    </div>
  )
}
