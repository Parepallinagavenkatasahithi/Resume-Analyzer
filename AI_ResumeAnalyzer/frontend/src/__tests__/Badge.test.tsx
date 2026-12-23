import React from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { describe, it, expect } from 'vitest';
import Badge, { getBadgeVariantClasses } from '../components/Badge';

describe('Badge component', () => {
  it('maps semantic variants to expected Tailwind styles', () => {
    expect(getBadgeVariantClasses('success')).toContain('bg-green-50');
    expect(getBadgeVariantClasses('warning')).toContain('bg-orange-50');
    expect(getBadgeVariantClasses('danger')).toContain('bg-red-50');
    expect(getBadgeVariantClasses('violet')).toContain('bg-violet-50');
  });

  it('renders children and variant styles', () => {
    const html = renderToStaticMarkup(<Badge variant="success">88/100</Badge>);
    expect(html).toContain('88/100');
    expect(html).toContain('bg-green-50');
  });
});
