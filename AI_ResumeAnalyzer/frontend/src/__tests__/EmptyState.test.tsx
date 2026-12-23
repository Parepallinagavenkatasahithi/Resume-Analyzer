import React from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { MemoryRouter } from 'react-router-dom';
import { describe, it, expect } from 'vitest';
import EmptyState from '../components/EmptyState';

describe('EmptyState component', () => {
  it('renders title, description, and link CTA when actionTo is provided', () => {
    const html = renderToStaticMarkup(
      <MemoryRouter>
        <EmptyState
          title="No analyses yet"
          description="Upload a resume to begin."
          actionLabel="Analyze Resume"
          actionTo="/analyze"
        />
      </MemoryRouter>
    );
    expect(html).toContain('No analyses yet');
    expect(html).toContain('Upload a resume to begin.');
    expect(html).toContain('href="/analyze"');
  });

  it('renders button CTA when onAction is provided without actionTo', () => {
    const html = renderToStaticMarkup(
      <EmptyState
        title="No matches"
        description="Try another filter."
        actionLabel="Reset filter"
        onAction={() => undefined}
      />
    );
    expect(html).toContain('<button');
    expect(html).toContain('Reset filter');
  });
});
