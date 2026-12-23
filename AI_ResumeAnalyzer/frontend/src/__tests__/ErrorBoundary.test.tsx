import React from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { MemoryRouter } from 'react-router-dom';
import { describe, it, expect } from 'vitest';
import ErrorBoundary from '../components/ErrorBoundary';
import { NotFound } from '../App';

describe('ErrorBoundary and NotFound fallback', () => {
  it('derives error state from thrown errors', () => {
    expect(ErrorBoundary.getDerivedStateFromError(new Error('Boom'))).toEqual({
      hasError: true,
      errorMessage: 'Boom',
    });
  });

  it('renders children when no error occurs and renders NotFound page', () => {
    const okHtml = renderToStaticMarkup(
      <ErrorBoundary>
        <span>Healthy UI</span>
      </ErrorBoundary>
    );
    expect(okHtml).toContain('Healthy UI');

    const notFoundHtml = renderToStaticMarkup(
      <MemoryRouter>
        <NotFound />
      </MemoryRouter>
    );
    expect(notFoundHtml).toContain('Page not found');
    expect(notFoundHtml).toContain('Back to Dashboard');
  });
});
