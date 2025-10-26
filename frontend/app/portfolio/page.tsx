'use client'

import { useState, useCallback } from 'react'
import { useDropzone } from 'react-dropzone'
import { validateFile, formatFileSize } from '@/lib/fileValidation'
import { generatePortfolio, getPortfolioDownloadUrl, type PortfolioData } from '@/lib/portfolioApi'

type TemplateStyle = 'modern' | 'minimal'

export default function PortfolioBuilder() {
  const [selectedFile, setSelectedFile] = useState<File | null>(null)
  const [selectedTemplate, setSelectedTemplate] = useState<TemplateStyle>('modern')
  const [validationError, setValidationError] = useState<string | null>(null)
  const [isLoading, setIsLoading] = useState(false)
  const [portfolioData, setPortfolioData] = useState<PortfolioData | null>(null)
  const [error, setError] = useState<string | null>(null)

  // Dropzone configuration
  const onDrop = useCallback((acceptedFiles: File[]) => {
    setValidationError(null)
    setError(null)
    setPortfolioData(null)

    if (acceptedFiles.length > 0) {
      const file = acceptedFiles[0]
      const validationResult = validateFile(file)

      if (validationResult) {
        setValidationError(validationResult.message)
        setSelectedFile(null)
      } else {
        setSelectedFile(file)
      }
    }
  }, [])

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'application/pdf': ['.pdf'],
      'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx']
    },
    maxFiles: 1,
    multiple: false
  })

  // Handle portfolio generation
  const handleGeneratePortfolio = async () => {
    if (!selectedFile) return

    setIsLoading(true)
    setError(null)

    try {
      const data = await generatePortfolio({
        file: selectedFile,
        templateStyle: selectedTemplate,
      })
      setPortfolioData(data)
    } catch (err: any) {
      const errorMsg = err.message || 'An unexpected error occurred'
      setError(errorMsg)
      console.error('Portfolio generation error:', err)
    } finally {
      setIsLoading(false)
    }
  }

  // Handle download
  const handleDownload = () => {
    if (!portfolioData?.portfolio_id) return
    window.open(getPortfolioDownloadUrl(portfolioData.portfolio_id), '_blank')
  }

  return (
    <main className="min-h-screen bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-4xl mx-auto">
        <div className="text-center mb-12">
          <h1 className="text-4xl font-bold text-gray-900 mb-4">
            Portfolio Builder
          </h1>
          <p className="text-lg text-gray-600">
            Upload your resume and select a template to generate your professional portfolio
          </p>
        </div>

        {/* File Upload */}
        <div className="bg-white rounded-lg shadow-md p-8 mb-8">
          <h2 className="text-2xl font-semibold text-gray-900 mb-4">
            Upload Resume
          </h2>

          <div
            {...getRootProps()}
            className={`border-2 border-dashed rounded-lg p-12 text-center cursor-pointer transition-colors ${
              isDragActive
                ? 'border-blue-500 bg-blue-50'
                : 'border-gray-300 hover:border-gray-400'
            }`}
            role="button"
            aria-label="Upload resume file (PDF or DOCX, max 5MB)"
            tabIndex={0}
          >
            <input {...getInputProps()} aria-label="Resume file input" />
            <div className="space-y-2">
              <svg
                className="mx-auto h-12 w-12 text-gray-400"
                stroke="currentColor"
                fill="none"
                viewBox="0 0 48 48"
                aria-hidden="true"
              >
                <path
                  d="M28 8H12a4 4 0 00-4 4v20m32-12v8m0 0v8a4 4 0 01-4 4H12a4 4 0 01-4-4v-4m32-4l-3.172-3.172a4 4 0 00-5.656 0L28 28M8 32l9.172-9.172a4 4 0 015.656 0L28 28m0 0l4 4m4-24h8m-4-4v8m-12 4h.02"
                  strokeWidth={2}
                  strokeLinecap="round"
                  strokeLinejoin="round"
                />
              </svg>
              <div className="text-gray-600">
                {isDragActive ? (
                  <p className="text-blue-600 font-medium">Drop your resume here...</p>
                ) : (
                  <>
                    <p className="font-medium">Drag and drop your resume, or click to browse</p>
                    <p className="text-sm text-gray-500 mt-1">PDF or DOCX (max 5MB)</p>
                  </>
                )}
              </div>
            </div>
          </div>

          {selectedFile && (
            <div className="mt-4 p-4 bg-green-50 border border-green-200 rounded-lg">
              <div className="flex items-center">
                <svg
                  className="h-5 w-5 text-green-500 mr-2"
                  fill="currentColor"
                  viewBox="0 0 20 20"
                >
                  <path
                    fillRule="evenodd"
                    d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z"
                    clipRule="evenodd"
                  />
                </svg>
                <span className="text-green-800 font-medium">{selectedFile.name}</span>
                <span className="text-green-600 text-sm ml-2">
                  ({formatFileSize(selectedFile.size)} MB)
                </span>
              </div>
            </div>
          )}

          {validationError && (
            <div className="mt-4 p-4 bg-red-50 border border-red-200 rounded-lg">
              <p className="text-red-800">{validationError}</p>
            </div>
          )}
        </div>

        {/* Template Selection */}
        <div className="bg-white rounded-lg shadow-md p-8 mb-8">
          <h2 className="text-2xl font-semibold text-gray-900 mb-4">
            Select Template
          </h2>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {/* Modern Template */}
            <button
              onClick={() => setSelectedTemplate('modern')}
              className={`p-6 border-2 rounded-lg text-left transition-all ${
                selectedTemplate === 'modern'
                  ? 'border-blue-500 bg-blue-50'
                  : 'border-gray-200 hover:border-gray-300'
              }`}
              aria-label="Select Modern Tech template"
              aria-pressed={selectedTemplate === 'modern'}
            >
              <div className="flex items-start justify-between mb-3">
                <h3 className="text-xl font-semibold text-gray-900">Modern Tech</h3>
                {selectedTemplate === 'modern' && (
                  <svg
                    className="h-6 w-6 text-blue-500"
                    fill="currentColor"
                    viewBox="0 0 20 20"
                  >
                    <path
                      fillRule="evenodd"
                      d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z"
                      clipRule="evenodd"
                    />
                  </svg>
                )}
              </div>
              <p className="text-gray-600 mb-4">
                Perfect for software engineers and tech professionals. Features a modern grid layout with blue/purple aesthetic.
              </p>
              <div className="bg-gradient-to-br from-blue-100 to-purple-100 h-32 rounded border border-gray-200 flex items-center justify-center">
                <span className="text-gray-500 text-sm">Preview</span>
              </div>
            </button>

            {/* Minimal Template */}
            <button
              onClick={() => setSelectedTemplate('minimal')}
              className={`p-6 border-2 rounded-lg text-left transition-all ${
                selectedTemplate === 'minimal'
                  ? 'border-blue-500 bg-blue-50'
                  : 'border-gray-200 hover:border-gray-300'
              }`}
              aria-label="Select Minimalist Monochrome template"
              aria-pressed={selectedTemplate === 'minimal'}
            >
              <div className="flex items-start justify-between mb-3">
                <h3 className="text-xl font-semibold text-gray-900">Minimalist Monochrome</h3>
                {selectedTemplate === 'minimal' && (
                  <svg
                    className="h-6 w-6 text-blue-500"
                    fill="currentColor"
                    viewBox="0 0 20 20"
                  >
                    <path
                      fillRule="evenodd"
                      d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z"
                      clipRule="evenodd"
                    />
                  </svg>
                )}
              </div>
              <p className="text-gray-600 mb-4">
                Ultra-clean and distraction-free design. Black and white aesthetic with extreme minimalism.
              </p>
              <div className="bg-gradient-to-br from-gray-100 to-gray-200 h-32 rounded border border-gray-300 flex items-center justify-center">
                <span className="text-gray-500 text-sm">Preview</span>
              </div>
            </button>
          </div>
        </div>

        {/* Generate Button */}
        <div className="text-center mb-8">
          <button
            onClick={handleGeneratePortfolio}
            disabled={!selectedFile || !!validationError || isLoading}
            className="px-8 py-4 bg-blue-600 text-white font-semibold rounded-lg hover:bg-blue-700 disabled:bg-gray-300 disabled:cursor-not-allowed transition-colors text-lg"
            aria-label={isLoading ? 'Generating portfolio, please wait' : 'Generate portfolio from uploaded resume'}
            aria-busy={isLoading}
          >
            {isLoading ? 'Generating...' : 'Generate Portfolio'}
          </button>
        </div>

        {/* Loading State */}
        {isLoading && (
          <div className="bg-white rounded-lg shadow-md p-12 text-center" role="status" aria-live="polite">
            <div className="flex flex-col items-center space-y-4">
              <div className="animate-spin rounded-full h-16 w-16 border-b-2 border-blue-600" aria-hidden="true"></div>
              <p className="text-xl font-medium text-gray-900">Generating your portfolio...</p>
              <p className="text-gray-600">This usually takes 20-30 seconds</p>
            </div>
          </div>
        )}

        {/* Error State */}
        {error && !isLoading && (
          <div className="bg-white rounded-lg shadow-md p-8" role="alert" aria-live="assertive">
            <div className="flex items-start">
              <svg
                className="h-6 w-6 text-red-500 mr-3 mt-0.5"
                fill="currentColor"
                viewBox="0 0 20 20"
              >
                <path
                  fillRule="evenodd"
                  d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z"
                  clipRule="evenodd"
                />
              </svg>
              <div className="flex-1">
                <h3 className="text-lg font-semibold text-red-800 mb-2">Error</h3>
                <p className="text-red-700 mb-4">{error}</p>
                <button
                  onClick={handleGeneratePortfolio}
                  className="px-4 py-2 bg-red-600 text-white font-medium rounded hover:bg-red-700 transition-colors"
                >
                  Retry
                </button>
              </div>
            </div>
          </div>
        )}

        {/* Success State */}
        {portfolioData && !isLoading && (
          <div className="bg-white rounded-lg shadow-md p-8" role="region" aria-label="Portfolio preview">
            <div className="flex items-start mb-6">
              <svg
                className="h-6 w-6 text-green-500 mr-3 mt-0.5"
                fill="currentColor"
                viewBox="0 0 20 20"
              >
                <path
                  fillRule="evenodd"
                  d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z"
                  clipRule="evenodd"
                />
              </svg>
              <div>
                <h3 className="text-lg font-semibold text-green-800">Portfolio generated successfully!</h3>
              </div>
            </div>

            <div className="space-y-6 mb-6">
              {portfolioData.portfolio.about && (
                <div>
                  <h4 className="font-semibold text-gray-900 mb-2">About</h4>
                  <p className="text-gray-700">{portfolioData.portfolio.about}</p>
                </div>
              )}

              {portfolioData.portfolio.skills && portfolioData.portfolio.skills.length > 0 && (
                <div>
                  <h4 className="font-semibold text-gray-900 mb-2">Skills</h4>
                  <div className="flex flex-wrap gap-2">
                    {portfolioData.portfolio.skills.map((skill, idx) => (
                      <span
                        key={idx}
                        className="px-3 py-1 bg-blue-100 text-blue-800 rounded-full text-sm"
                      >
                        {skill}
                      </span>
                    ))}
                  </div>
                </div>
              )}

              {portfolioData.portfolio.experience && portfolioData.portfolio.experience.length > 0 && (
                <div>
                  <h4 className="font-semibold text-gray-900 mb-2">Experience</h4>
                  <div className="space-y-3">
                    {portfolioData.portfolio.experience.map((exp, idx) => (
                      <div key={idx} className="border-l-2 border-gray-300 pl-4">
                        <h5 className="font-medium text-gray-900">{exp.title}</h5>
                        <p className="text-gray-600 text-sm">{exp.company}</p>
                        <p className="text-gray-700 text-sm mt-1">{exp.description}</p>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {portfolioData.portfolio.projects && portfolioData.portfolio.projects.length > 0 && (
                <div>
                  <h4 className="font-semibold text-gray-900 mb-2">Projects</h4>
                  <div className="space-y-3">
                    {portfolioData.portfolio.projects.map((project, idx) => (
                      <div key={idx} className="border-l-2 border-blue-300 pl-4">
                        <h5 className="font-medium text-gray-900">{project.title}</h5>
                        <p className="text-gray-700 text-sm mt-1">{project.description}</p>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </div>

            <button
              onClick={handleDownload}
              className="w-full px-6 py-3 bg-green-600 text-white font-semibold rounded-lg hover:bg-green-700 transition-colors"
              aria-label="Download generated portfolio as ZIP file"
            >
              Download Portfolio
            </button>
          </div>
        )}
      </div>
    </main>
  )
}
