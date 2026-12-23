import React from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { describe, it, expect } from 'vitest';
import ScoreRing, { clampScore, getScoreStrokeColor } from '../components/ScoreRing';

describe('ScoreRing component', () => {
  it('clamps scores to [0, 100] and selects semantic stroke colors', () => {
    expect(clampScore(-10)).toBe(0);
    expect(clampScore(140)).toBe(100);
    expect(clampScore(82.6)).toBe(83);
    expect(getScoreStrokeColor(85)).toBe('#16A34A');
    expect(getScoreStrokeColor(65)).toBe('#7C3AED');
    expect(getScoreStrokeColor(40)).toBe('#EA580C');
  });

  it('renders accessible progressbar ARIA attributes', () => {
    const html = renderToStaticMarkup(<ScoreRing score={88} label="Resume ATS Score" />);
    expect(html).toContain('role="progressbar"');
    expect(html).toContain('aria-valuenow="88"');
    expect(html).toContain('aria-label="Resume ATS Score"');
    expect(html).toContain('88%');
  });
});
