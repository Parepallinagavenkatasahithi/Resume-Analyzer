import { useCallback, useState } from 'react';

export interface AsyncState<T> {
  loading: boolean;
  error: string | null;
  data: T | null;
}

export function extractAsyncError(err: unknown, fallback: string = 'Request failed'): string {
  if (typeof err === 'object' && err !== null) {
    const maybeAxios = err as { response?: { data?: { detail?: unknown } }; message?: unknown };
    const detail = maybeAxios.response?.data?.detail;
    if (typeof detail === 'string' && detail.trim()) {
      return detail;
    }
    if (typeof maybeAxios.message === 'string' && maybeAxios.message.trim()) {
      return maybeAxios.message;
    }
  }
  return fallback;
}

export function useAsyncAction<TArgs extends unknown[], TResult>(
  action: (...args: TArgs) => Promise<TResult>,
  fallbackError: string = 'Request failed'
) {
  const [state, setState] = useState<AsyncState<TResult>>({
    loading: false,
    error: null,
    data: null,
  });

  const execute = useCallback(
    async (...args: TArgs): Promise<TResult | null> => {
      setState((prev) => ({ ...prev, loading: true, error: null }));
      try {
        const result = await action(...args);
        setState({ loading: false, error: null, data: result });
        return result;
      } catch (err) {
        setState((prev) => ({
          ...prev,
          loading: false,
          error: extractAsyncError(err, fallbackError),
        }));
        return null;
      }
    },
    [action, fallbackError]
  );

  const reset = useCallback(() => {
    setState({ loading: false, error: null, data: null });
  }, []);

  return { ...state, execute, reset };
}
