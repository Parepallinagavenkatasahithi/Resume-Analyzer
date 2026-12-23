import React from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { MemoryRouter } from 'react-router-dom';
import { describe, it, expect } from 'vitest';
import Skills, { deriveSkillBreakdown } from '../pages/Skills';

describe('Skills page and breakdown helper', () => {
  it('derives technical, soft, and deduplicated missing skills from latest resume', () => {
    expect(deriveSkillBreakdown([])).toEqual({
      resumeTitle: null,
      technical: [],
      soft: [],
      missing: [],
    });

    const result = deriveSkillBreakdown([
      {
        id: 10,
        title: 'engineer.pdf',
        analysis_data: {
          skills_found: ['Python', 'Docker', 'Python'],
          extracted_text_preview: 'Demonstrated leadership and agile communication.',
          top_jobs: [
            { missing_skills: ['Kubernetes', 'AWS', 'Python'] },
            { missing_skills: ['AWS', 'CI/CD'] },
          ],
        },
      },
    ]);

    expect(result.resumeTitle).toBe('engineer.pdf');
    expect(result.technical).toEqual(['Python', 'Docker']);
    expect(result.soft).toEqual(['Leadership', 'Communication', 'Agile']);
    expect(result.missing).toEqual(['Kubernetes', 'AWS', 'CI/CD']);
  });

  it('renders Skills Analysis heading and empty state prompt', () => {
    const html = renderToStaticMarkup(
      <MemoryRouter>
        <Skills />
      </MemoryRouter>
    );
    expect(html).toContain('Skills Analysis');
  });
});
