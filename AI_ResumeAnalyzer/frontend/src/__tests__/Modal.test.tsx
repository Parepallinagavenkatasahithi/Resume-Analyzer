import React from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { describe, it, expect } from 'vitest';
import Modal from '../components/Modal';

describe('Accessible Modal component', () => {
  it('renders nothing when closed', () => {
    const html = renderToStaticMarkup(
      <Modal open={false} title="Hidden" onClose={() => undefined}>
        <p>Body</p>
      </Modal>
    );
    expect(html).toBe('');
  });

  it('renders dialog ARIA attributes and title when open', () => {
    const html = renderToStaticMarkup(
      <Modal open={true} title="Confirm Action" onClose={() => undefined}>
        <p>Are you sure?</p>
      </Modal>
    );
    expect(html).toContain('role="dialog"');
    expect(html).toContain('aria-modal="true"');
    expect(html).toContain('Confirm Action');
    expect(html).toContain('aria-label="Close dialog"');
  });
});
