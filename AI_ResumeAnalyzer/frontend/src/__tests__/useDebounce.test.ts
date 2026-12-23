import { describe, it, expect, vi } from 'vitest';
import { scheduleDebouncedUpdate } from '../hooks/useDebounce';

describe('useDebounce scheduling helper', () => {
  it('invokes update callback only after delay and supports cancellation', () => {
    vi.useFakeTimers();
    const onUpdate = vi.fn();

    const cancelFirst = scheduleDebouncedUpdate('first', 300, onUpdate);
    vi.advanceTimersByTime(150);
    cancelFirst();

    scheduleDebouncedUpdate('second', 300, onUpdate);
    vi.advanceTimersByTime(299);
    expect(onUpdate).not.toHaveBeenCalled();

    vi.advanceTimersByTime(1);
    expect(onUpdate).toHaveBeenCalledTimes(1);
    expect(onUpdate).toHaveBeenCalledWith('second');
    vi.useRealTimers();
  });
});
