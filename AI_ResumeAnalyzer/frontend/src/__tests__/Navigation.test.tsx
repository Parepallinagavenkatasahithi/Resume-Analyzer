import React from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { MemoryRouter } from 'react-router-dom';
import { describe, it, expect } from 'vitest';
import Header, { formatPageTitle } from '../components/Header';
import Sidebar from '../components/Sidebar';

describe('Header and Sidebar navigation', () => {
  it('formats route pathnames into human-readable titles', () => {
    expect(formatPageTitle('/')).toBe('Dashboard');
    expect(formatPageTitle('/job-matcher')).toBe('Job Matcher');
    expect(formatPageTitle('/analyze')).toBe('Analyze');
  });

  it('renders ARIA attributes on Header and Sidebar', () => {
    const headerHtml = renderToStaticMarkup(
      <MemoryRouter initialEntries={['/job-matcher']}>
        <Header />
      </MemoryRouter>
    );
    expect(headerHtml).toContain('Job Matcher');
    expect(headerHtml).toContain('aria-label="Notifications"');
    expect(headerHtml).toContain('aria-haspopup="menu"');

    const sidebarHtml = renderToStaticMarkup(
      <MemoryRouter>
        <Sidebar />
      </MemoryRouter>
    );
    expect(sidebarHtml).toContain('aria-label="Primary navigation"');
    expect(sidebarHtml).toContain('Job Matcher');
  });
});
