import React from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { MemoryRouter } from 'react-router-dom';
import { describe, it, expect } from 'vitest';
import Analyze, { validateResumeFile } from '../pages/Analyze';

describe('Analyze page and file validation', () => {
  it('validates supported extensions, empty files, and 5 MB limit', () => {
    expect(validateResumeFile({ name: 'cv.pdf', size: 1024 })).toBeNull();
    expect(validateResumeFile({ name: 'cv.DOCX', size: 2048 })).toBeNull();
    expect(validateResumeFile({ name: 'malware.exe', size: 512 })).toBe(
      'Only PDF, DOCX, and TXT files are supported.'
    );
    expect(validateResumeFile({ name: 'empty.txt', size: 0 })).toBe('Selected file is empty.');
    expect(validateResumeFile({ name: 'huge.pdf', size: 6 * 1024 * 1024 })).toBe(
      'File size exceeds the 5 MB limit.'
    );
  });

  it('renders upload dropzone with accessible file input', () => {
    const html = renderToStaticMarkup(
      <MemoryRouter>
        <Analyze />
      </MemoryRouter>
    );
    expect(html).toContain('Analyze your resume');
    expect(html).toContain('aria-label="Upload resume file"');
  });
});
