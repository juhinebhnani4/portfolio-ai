/**
 * Portfolio API service layer
 * Centralizes all API calls for portfolio operations
 */

export interface PortfolioGenerateRequest {
  file: File
  templateStyle: 'modern' | 'minimal'
}

export interface PortfolioData {
  portfolio_id: string
  resume_id: string
  portfolio: {
    about?: string
    projects?: Array<{ title: string; description: string }>
    skills?: string[]
    experience?: Array<{ title: string; company: string; description: string }>
  }
}

export interface ApiError {
  message: string
  status: number
}

/**
 * Gets the API base URL from environment or defaults to localhost
 */
function getApiUrl(): string {
  return process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'
}

/**
 * Generates a portfolio from an uploaded resume
 * @param request - The file and template style
 * @returns Portfolio data with IDs
 * @throws ApiError if request fails
 */
export async function generatePortfolio(
  request: PortfolioGenerateRequest
): Promise<PortfolioData> {
  const formData = new FormData()
  formData.append('file', request.file)
  formData.append('template_style', request.templateStyle)

  const response = await fetch(`${getApiUrl()}/api/portfolio/generate`, {
    method: 'POST',
    body: formData,
  })

  if (!response.ok) {
    let errorMessage: string

    switch (response.status) {
      case 400:
        errorMessage = 'Unsupported file format'
        break
      case 413:
        errorMessage = 'File too large (max 5MB)'
        break
      case 500:
        errorMessage = 'Processing failed, please try again'
        break
      default:
        errorMessage = `Request failed with status ${response.status}`
    }

    throw {
      message: errorMessage,
      status: response.status,
    } as ApiError
  }

  return await response.json()
}

/**
 * Gets the download URL for a portfolio
 * @param portfolioId - The portfolio ID
 * @returns Full download URL
 */
export function getPortfolioDownloadUrl(portfolioId: string): string {
  return `${getApiUrl()}/api/portfolio/download/${portfolioId}`
}
