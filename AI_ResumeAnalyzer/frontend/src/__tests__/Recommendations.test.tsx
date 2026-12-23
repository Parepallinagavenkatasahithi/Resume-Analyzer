import React from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { MemoryRouter } from 'react-router-dom';
import { describe, it, expect } from 'vitest';
import Recommendations, { buildRecommendationsFromAnalysis } from '../pages/Recommendations';

describe('Recommendations page and generator', () => {
  it('builds prioritized recommendations from latest analysis data', () => {
    expect(buildRecommendationsFromAnalysis(null)).toEqual([]);

    const weak = buildRecommendationsFromAnalysis({
      id: 1,
      title: 'draft.pdf',
      score: 40,
      analysis_data: {
        skills_found: ['Python'],
        detected_sections: ['Experience'],
        quantified_metrics_count: 0,
        top_jobs: [{ title: 'Backend Engineer', missing_skills: ['Docker', 'SQL'] }],
      },
    });
    expect(weak.some((r) => r.priority === 'High')).toBe(true);
    expect(weak.some((r) => r.fix.includes('Docker, SQL'))).toBe(true);

    const strong = buildRecommendationsFromAnalysis({
      id: 2,
      title: 'strong.pdf',
      score: 95,
      analysis_data: {
        skills_found: ['Python', 'FastAPI', 'SQL', 'Docker', 'AWS', 'Git'],
        detected_sections: ['Summary', 'Experience', 'Education', 'Skills'],
        quantified_metrics_count: 4,
        top_jobs: [{ title: 'Backend Engineer', missing_skills: [] }],
      },
    });
    expect(strong).toHaveLength(1);
    expect(strong[0].priority).toBe('Low');
  });

  it('renders Smart Recommendations heading', () => {
    const html = renderToStaticMarkup(
      <MemoryRouter>
        <Recommendations />
      </MemoryRouter>
    );
    expect(html).toContain('Smart Recommendations');
  });
});
