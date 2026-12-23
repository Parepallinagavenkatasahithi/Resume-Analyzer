import axios from 'axios';

export function resolveApiBaseUrl(envUrl?: string): string {
  const trimmed = (envUrl ?? '').trim();
  return (trimmed || 'http://localhost:8000').replace(/\/+$/, '');
}

export function getStoredToken(): string | null {
  try {
    if (typeof localStorage === 'undefined') return null;
    return localStorage.getItem('token');
  } catch {
    return null;
  }
}

export function getErrorMessage(err: unknown, fallback: string): string {
  if (axios.isAxiosError(err)) {
    const detail = err.response?.data?.detail;
    if (typeof detail === 'string' && detail.trim()) {
      return detail;
    }
  }
  return fallback;
}

const envBaseUrl = (import.meta as unknown as { env?: Record<string, string> }).env?.VITE_API_URL;

export const api = axios.create({
  baseURL: resolveApiBaseUrl(envBaseUrl),
  timeout: 30000,
});

api.interceptors.request.use((config) => {
  const token = getStoredToken();
  if (token && !config.headers.Authorization) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});
