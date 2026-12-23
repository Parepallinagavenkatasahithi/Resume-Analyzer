import { describe, it, expect } from 'vitest';
import { extractAsyncError } from '../hooks/useAsyncAction';

describe('useAsyncAction error extraction', () => {
  it('prefers API response detail, then Error.message, then fallback', () => {
    const axiosLike = { response: { data: { detail: 'Unauthorized' } }, message: 'Request failed' };
    expect(extractAsyncError(axiosLike)).toBe('Unauthorized');

    expect(extractAsyncError(new Error('Network timeout'))).toBe('Network timeout');
    expect(extractAsyncError(null, 'Custom fallback')).toBe('Custom fallback');
  });
});
