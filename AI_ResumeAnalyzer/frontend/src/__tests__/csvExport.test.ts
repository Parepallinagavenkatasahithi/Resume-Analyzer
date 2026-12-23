import { describe, it, expect } from 'vitest';
import { buildHistoryCsv, escapeCsvCell } from '../utils/csvExport';

describe('Frontend CSV export helper', () => {
  it('neutralizes formula prefixes and escapes quotes/commas', () => {
    expect(escapeCsvCell('=HYPERLINK("http://evil")')).toBe('"\'=HYPERLINK(""http://evil"")"');
    expect(escapeCsvCell('+SUM(A1:A2)')).toBe("'+SUM(A1:A2)");
    expect(escapeCsvCell('Resume, 2026.pdf')).toBe('"Resume, 2026.pdf"');
    expect(escapeCsvCell('clean.pdf')).toBe('clean.pdf');
  });

  it('builds valid CSV output with header and sanitized rows', () => {
    const csv = buildHistoryCsv([
      { id: 1, title: '=cmd|calc', score: 85, created_at: '2026-01-10T10:00:00Z' },
    ]);
    expect(csv).toBe("ID,Title,ATS Score,Created At\n1,'=cmd|calc,85,2026-01-10T10:00:00Z");
  });
});
