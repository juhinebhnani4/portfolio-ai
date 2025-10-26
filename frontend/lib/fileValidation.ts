/**
 * File validation utilities for resume uploads
 */

export const VALID_FILE_TYPES = [
  'application/pdf',
  'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
] as const

export const MAX_FILE_SIZE = 5 * 1024 * 1024 // 5MB in bytes

export interface ValidationError {
  message: string
  code: 'INVALID_TYPE' | 'FILE_TOO_LARGE'
}

/**
 * Validates a file for resume upload
 * @param file - The file to validate
 * @returns null if valid, or a ValidationError object if invalid
 */
export function validateFile(file: File): ValidationError | null {
  // Check file type
  if (!VALID_FILE_TYPES.includes(file.type as any)) {
    return {
      message: 'Unsupported file format. Please upload PDF or DOCX files only.',
      code: 'INVALID_TYPE'
    }
  }

  // Check file size
  if (file.size > MAX_FILE_SIZE) {
    return {
      message: 'File too large (max 5MB). Please upload a smaller file.',
      code: 'FILE_TOO_LARGE'
    }
  }

  return null
}

/**
 * Formats file size in human-readable format
 * @param bytes - File size in bytes
 * @returns Formatted string (e.g., "2.45 MB")
 */
export function formatFileSize(bytes: number): string {
  return (bytes / 1024 / 1024).toFixed(2)
}
