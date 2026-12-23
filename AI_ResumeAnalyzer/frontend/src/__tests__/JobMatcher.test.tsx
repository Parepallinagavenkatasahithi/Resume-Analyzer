import React from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { describe, it, expect } from 'vitest';
import JobMatcher, { getMatchBadgeTone } from '../pages/JobMatcher';

describe('JobMatcher page and scoring helper', () => {
  it('selects semantic badge styles based on match score thresholds', () => {
    expect(getMatchBadgeTone(85)).toContain('text-green-700');
    expect(getMatchBadgeTone(60)).toContain('text-violet-600');
    expect(getMatchBadgeTone(30)).toContain('text-orange-700');
  });

  it('renders labeled job description textarea and disabled analyze CTA', () => {
    const html = renderToStaticMarkup(<JobMatcher />);
    expect(html).toContain('Compare your resume with a job');
    expect(html).toContain('id="job-description-input"');
    expect(html).toContain('disabled=""');
  });
});
