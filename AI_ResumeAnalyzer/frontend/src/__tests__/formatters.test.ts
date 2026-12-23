import { describe, it, expect } from 'vitest';
import { formatFileSize, formatUtcDate, getScoreLabel } from '../utils/formatters';

describe('Frontend formatting helpers', () => {
  it('formats file sizes cleanly across B, KB, and MB', () => {
    expect(formatFileSize(0)).toBe('0 B');
    expect(formatFileSize(512)).toBe('512 B');
    expect(formatFileSize(2048)).toBe('2.0 KB');
    expect(formatFileSize(1.5 * 1024 * 1024)).toBe('1.50 MB');
  });

  it('parses naive and Z-suffixed UTC timestamps safely', () => {
    expect(formatUtcDate('2026-01-15T12:00:00')).toBe('Jan 15, 2026');
    expect(formatUtcDate('2026-01-15T12:00:00Z')).toBe('Jan 15, 2026');
    expect(formatUtcDate('not-a-date')).toBe('Invalid date');
  });

  it('maps ATS scores to quality tier labels', () => {
    expect(getScoreLabel(90)).toBe('Excellent');
    expect(getScoreLabel(75)).toBe('Good');
    expect(getScoreLabel(55)).toBe('Fair');
    expect(getScoreLabel(30)).toBe('Needs Improvement');
  });
});
