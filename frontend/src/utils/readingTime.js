// Reading time calculations based on NYS DMV IPIRP requirements
// Standard reading speed: 200-250 words per minute (using 225 wpm average)
// Minimum reading time ensures compliance with DMV educational standards

const WORDS_PER_MINUTE = 225;
const MIN_READING_SECONDS_PER_WORD = 60 / WORDS_PER_MINUTE; // ~0.267 seconds per word

/**
 * Calculate required reading time based on text content
 * @param {string} text - The text content to analyze
 * @returns {number} Required reading time in seconds
 */
export const calculateReadingTime = (text) => {
  if (!text) return 0;
  
  // Remove HTML tags and extra whitespace
  const cleanText = text.replace(/<[^>]*>/g, '').replace(/\s+/g, ' ').trim();
  
  // Count words
  const wordCount = cleanText.split(' ').filter(word => word.length > 0).length;
  
  // Calculate minimum reading time in seconds
  const readingTimeSeconds = Math.ceil(wordCount * MIN_READING_SECONDS_PER_WORD);
  
  // Add buffer for comprehension (20% additional time)
  return Math.ceil(readingTimeSeconds * 1.2);
};

/**
 * Calculate required reading time for multiple sections
 * @param {Array} sections - Array of section objects with content
 * @returns {number} Total required reading time in seconds
 */
export const calculateSectionReadingTime = (sections) => {
  if (!Array.isArray(sections)) return 0;
  
  return sections.reduce((total, section) => {
    return total + calculateReadingTime(section.content || '');
  }, 0);
};

/**
 * Convert seconds to minutes for display
 * @param {number} seconds - Time in seconds
 * @returns {number} Time in minutes (rounded up)
 */
export const secondsToMinutes = (seconds) => {
  return Math.ceil(seconds / 60);
};

/**
 * Format time for display (e.g., "5m 30s" or "1h 15m")
 * @param {number} seconds - Time in seconds
 * @returns {string} Formatted time string
 */
export const formatReadingTime = (seconds) => {
  if (seconds < 60) {
    return `${seconds}s`;
  }
  
  const minutes = Math.floor(seconds / 60);
  const remainingSeconds = seconds % 60;
  
  if (minutes < 60) {
    return remainingSeconds > 0 ? `${minutes}m ${remainingSeconds}s` : `${minutes}m`;
  }
  
  const hours = Math.floor(minutes / 60);
  const remainingMinutes = minutes % 60;
  
  if (remainingMinutes === 0) {
    return `${hours}h`;
  }
  
  return `${hours}h ${remainingMinutes}m`;
};

/**
 * Get word count from text
 * @param {string} text - The text to count words in
 * @returns {number} Number of words
 */
export const getWordCount = (text) => {
  if (!text) return 0;
  
  const cleanText = text.replace(/<[^>]*>/g, '').replace(/\s+/g, ' ').trim();
  return cleanText.split(' ').filter(word => word.length > 0).length;
};

/**
 * Check if minimum reading time has been met
 * @param {number} timeSpent - Time spent reading in seconds
 * @param {number} requiredTime - Required reading time in seconds
 * @returns {boolean} Whether minimum time has been met
 */
export const hasMetMinimumTime = (timeSpent, requiredTime) => {
  return timeSpent >= requiredTime;
};

/**
 * Calculate progress percentage for reading time
 * @param {number} timeSpent - Time spent reading in seconds
 * @param {number} requiredTime - Required reading time in seconds
 * @returns {number} Progress percentage (0-100)
 */
export const calculateReadingProgress = (timeSpent, requiredTime) => {
  if (requiredTime === 0) return 100;
  return Math.min(Math.round((timeSpent / requiredTime) * 100), 100);
};