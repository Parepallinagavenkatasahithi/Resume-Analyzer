import { useEffect, useState } from 'react';

export function scheduleDebouncedUpdate<T>(
  value: T,
  delayMs: number,
  onUpdate: (val: T) => void
): () => void {
  const timer = setTimeout(() => onUpdate(value), Math.max(0, delayMs));
  return () => clearTimeout(timer);
}

export function useDebounce<T>(value: T, delayMs: number = 300): T {
  const [debouncedValue, setDebouncedValue] = useState<T>(value);

  useEffect(() => {
    return scheduleDebouncedUpdate(value, delayMs, setDebouncedValue);
  }, [value, delayMs]);

  return debouncedValue;
}
