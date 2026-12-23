import React from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { describe, it, expect } from 'vitest';
import Settings, { validateSettingsUpdate } from '../pages/Settings';

describe('Settings page and validation', () => {
  it('validates name and optional password update fields', () => {
    expect(validateSettingsUpdate('   ', '', '')).toBe('Full name cannot be empty.');
    expect(validateSettingsUpdate('Ada', 'short', 'short')).toBe(
      'New password must be at least 8 characters.'
    );
    expect(validateSettingsUpdate('Ada', 'strongpass1', 'mismatch1')).toBe(
      'New passwords do not match.'
    );
    expect(validateSettingsUpdate('Ada', '', '')).toBeNull();
    expect(validateSettingsUpdate('Ada', 'strongpass1', 'strongpass1')).toBeNull();
  });

  it('renders labeled settings inputs', () => {
    const html = renderToStaticMarkup(<Settings />);
    expect(html).toContain('Account Settings');
    expect(html).toContain('for="settings-name"');
    expect(html).toContain('for="settings-password"');
  });
});
