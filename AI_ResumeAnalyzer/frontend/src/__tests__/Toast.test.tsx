import React from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { describe, it, expect } from 'vitest';
import { getToastToneClasses, ToastProvider } from '../components/Toast';

describe('Toast notification provider', () => {
  it('returns semantic styling classes per toast tone', () => {
    expect(getToastToneClasses('success')).toContain('bg-green-50');
    expect(getToastToneClasses('error')).toContain('bg-red-50');
    expect(getToastToneClasses('info')).toContain('bg-violet-50');
  });

  it('renders children and aria-live container', () => {
    const html = renderToStaticMarkup(
      <ToastProvider>
        <span>App Content</span>
      </ToastProvider>
    );
    expect(html).toContain('App Content');
    expect(html).toContain('aria-live="polite"');
  });
});
