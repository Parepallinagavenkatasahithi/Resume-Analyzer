import React from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { MemoryRouter } from 'react-router-dom';
import { describe, it, expect } from 'vitest';
import Dashboard, { computeDashboardStats, getGreeting } from '../pages/Dashboard';

describe('Dashboard page and stat helpers', () => {
  it('returns time-appropriate greeting', () => {
    expect(getGreeting(new Date('2026-01-01T09:00:00'))).toBe('Good morning');
    expect(getGreeting(new Date('2026-01-01T14:00:00'))).toBe('Good afternoon');
    expect(getGreeting(new Date('2026-01-01T20:00:00'))).toBe('Good evening');
  });

  it('computes dashboard metrics from analysis history', () => {
    expect(computeDashboardStats([])).toEqual({
      latestScore: null,
      topMatchScore: null,
      skillsDetected: null,
      totalAnalyzed: 0,
    });

    const stats = computeDashboardStats([
      {
        id: 1,
        title: 'resume.pdf',
        score: 82,
        created_at: '2026-01-01T10:00:00Z',
        analysis_data: {
          skills_found: ['Python', 'FastAPI', 'SQL'],
          top_jobs: [{ match_score: 75 }],
        },
      },
    ]);
    expect(stats).toEqual({
      latestScore: 82,
      topMatchScore: 75,
      skillsDetected: 3,
      totalAnalyzed: 1,
    });
  });

  it('renders dashboard KPI cards and recent analysis section', () => {
    const html = renderToStaticMarkup(
      <MemoryRouter>
        <Dashboard />
      </MemoryRouter>
    );
    expect(html).toContain('Analyze New Resume');
    expect(html).toContain('Recent Analysis');
  });
});
