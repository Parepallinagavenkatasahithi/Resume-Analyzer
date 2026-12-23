import { describe, it, expect } from 'vitest';
import { AxiosError, AxiosHeaders } from 'axios';
import { getErrorMessage, resolveApiBaseUrl } from '../services/api';

describe('API service helpers', () => {
  it('resolves default and custom API base URLs cleanly', () => {
    expect(resolveApiBaseUrl(undefined)).toBe('http://localhost:8000');
    expect(resolveApiBaseUrl('   ')).toBe('http://localhost:8000');
    expect(resolveApiBaseUrl('https://api.resumeai.dev/')).toBe('https://api.resumeai.dev');
  });

  it('extracts backend detail messages from Axios errors with fallback', () => {
    const errWithDetail = new AxiosError('Bad Request', '400', undefined, undefined, {
      status: 400,
      statusText: 'Bad Request',
      headers: new AxiosHeaders(),
      config: { headers: new AxiosHeaders() },
      data: { detail: 'Email already registered' },
    });
    expect(getErrorMessage(errWithDetail, 'Fallback')).toBe('Email already registered');
    expect(getErrorMessage(new Error('Network'), 'Fallback')).toBe('Fallback');
  });
});
