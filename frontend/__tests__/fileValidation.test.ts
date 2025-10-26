import { describe, it, expect } from 'vitest'
import { validateFile, formatFileSize, MAX_FILE_SIZE } from '../lib/fileValidation'

describe('validateFile', () => {
  it('should return null for valid PDF file', () => {
    const validPdfFile = new File(['content'], 'resume.pdf', {
      type: 'application/pdf',
    })
    const result = validateFile(validPdfFile)
    expect(result).toBeNull()
  })

  it('should return null for valid DOCX file', () => {
    const validDocxFile = new File(['content'], 'resume.docx', {
      type: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
    })
    const result = validateFile(validDocxFile)
    expect(result).toBeNull()
  })

  it('should return error for invalid file type', () => {
    const invalidFile = new File(['content'], 'resume.txt', {
      type: 'text/plain',
    })
    const result = validateFile(invalidFile)
    expect(result).not.toBeNull()
    expect(result?.code).toBe('INVALID_TYPE')
    expect(result?.message).toContain('Unsupported file format')
  })

  it('should return error for file exceeding max size', () => {
    // Create a file larger than 5MB
    const largeContent = new Array(MAX_FILE_SIZE + 1024).fill('a').join('')
    const largeFile = new File([largeContent], 'large-resume.pdf', {
      type: 'application/pdf',
    })
    const result = validateFile(largeFile)
    expect(result).not.toBeNull()
    expect(result?.code).toBe('FILE_TOO_LARGE')
    expect(result?.message).toContain('File too large')
  })

  it('should accept file at exactly max size', () => {
    // Create a file at exactly 5MB
    const content = new Array(MAX_FILE_SIZE).fill('a').join('')
    const maxSizeFile = new File([content], 'max-resume.pdf', {
      type: 'application/pdf',
    })
    const result = validateFile(maxSizeFile)
    expect(result).toBeNull()
  })

  it('should reject empty file type', () => {
    const noTypeFile = new File(['content'], 'resume.pdf', {
      type: '',
    })
    const result = validateFile(noTypeFile)
    expect(result).not.toBeNull()
    expect(result?.code).toBe('INVALID_TYPE')
  })

  it('should reject image files', () => {
    const imageFile = new File(['content'], 'image.png', {
      type: 'image/png',
    })
    const result = validateFile(imageFile)
    expect(result).not.toBeNull()
    expect(result?.code).toBe('INVALID_TYPE')
  })

  it('should reject JSON files', () => {
    const jsonFile = new File(['{}'], 'data.json', {
      type: 'application/json',
    })
    const result = validateFile(jsonFile)
    expect(result).not.toBeNull()
    expect(result?.code).toBe('INVALID_TYPE')
  })
})

describe('formatFileSize', () => {
  it('should format bytes to MB with 2 decimal places', () => {
    const oneMB = 1024 * 1024
    expect(formatFileSize(oneMB)).toBe('1.00')
  })

  it('should format partial MB correctly', () => {
    const bytes = 2.5 * 1024 * 1024
    expect(formatFileSize(bytes)).toBe('2.50')
  })

  it('should format small files correctly', () => {
    const bytes = 500 * 1024 // 500 KB
    expect(formatFileSize(bytes)).toBe('0.49')
  })

  it('should handle zero bytes', () => {
    expect(formatFileSize(0)).toBe('0.00')
  })

  it('should format 5MB correctly', () => {
    expect(formatFileSize(MAX_FILE_SIZE)).toBe('5.00')
  })
})
