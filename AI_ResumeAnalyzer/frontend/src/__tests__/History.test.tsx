import React from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { describe, it, expect } from 'vitest';
import History, { filterHistoryItems, HistoryItem } from '../pages/History';

describe('History page and filtering', () => {
  const sampleItems: HistoryItem[] = [
    { id: 1, title: 'Backend_Resume.pdf', score: 88, created_at: '2026-01-10T10:00:00Z' },
    { id: 2, title: 'Frontend_CV.docx', score: 74, created_at: '2026-01-11T10:00:00Z' },
  ];

  it('filters history items by title or score case-insensitively', () => {
    expect(filterHistoryItems(sampleItems, '')).toHaveLength(2);
    expect(filterHistoryItems(sampleItems, 'backend')).toEqual([sampleItems[0]]);
    expect(filterHistoryItems(sampleItems, '74')).toEqual([sampleItems[1]]);
    expect(filterHistoryItems(sampleItems, 'nonexistent')).toEqual([]);
  });

  it('renders accessible search input and heading', () => {
    const html = renderToStaticMarkup(<History />);
    expect(html).toContain('Analysis History');
    expect(html).toContain('aria-label="Search resumes"');
  });
});
