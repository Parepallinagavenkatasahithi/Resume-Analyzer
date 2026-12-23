import React from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { MemoryRouter } from 'react-router-dom';
import { describe, it, expect } from 'vitest';
import Layout from '../layouts/Layout';

describe('Layout shell accessibility and responsiveness', () => {
  it('renders skip-to-content link, main landmark, and mobile menu toggle', () => {
    const html = renderToStaticMarkup(
      <MemoryRouter>
        <Layout />
      </MemoryRouter>
    );
    expect(html).toContain('Skip to main content');
    expect(html).toContain('id="main-content"');
    expect(html).toContain('aria-label="Open navigation menu"');
  });
});
