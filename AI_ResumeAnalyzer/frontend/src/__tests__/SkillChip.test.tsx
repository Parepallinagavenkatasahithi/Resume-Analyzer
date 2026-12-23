import React from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { describe, it, expect } from 'vitest';
import SkillChip, { getSkillChipClasses } from '../components/SkillChip';

describe('SkillChip component', () => {
  it('applies tone and selection styles cleanly', () => {
    expect(getSkillChipClasses('matched', false)).toContain('bg-green-50');
    expect(getSkillChipClasses('missing', false)).toContain('bg-orange-50');
    expect(getSkillChipClasses('default', true)).toContain('bg-violet-600');
  });

  it('renders accessible selection and remove controls', () => {
    const html = renderToStaticMarkup(
      <SkillChip
        label="TypeScript"
        tone="matched"
        selected={true}
        onSelect={() => undefined}
        onRemove={() => undefined}
      />
    );
    expect(html).toContain('TypeScript');
    expect(html).toContain('aria-pressed="true"');
    expect(html).toContain('aria-label="Remove TypeScript"');
  });
});
