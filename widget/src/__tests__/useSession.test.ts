import { describe, it, expect, beforeEach } from 'vitest';
import { renderHook } from '@testing-library/react';
import { useSession } from '../hooks/useSession';

describe('useSession', () => {
  beforeEach(() => {
    sessionStorage.clear();
  });

  it('returns a non-empty string', () => {
    const { result } = renderHook(() => useSession());
    expect(result.current).toBeTruthy();
    expect(typeof result.current).toBe('string');
  });

  it('returns the same ID on re-render', () => {
    const { result, rerender } = renderHook(() => useSession());
    const first = result.current;
    rerender();
    expect(result.current).toBe(first);
  });

  it('returns the same ID across separate hook instances (same session)', () => {
    const { result: r1 } = renderHook(() => useSession());
    const { result: r2 } = renderHook(() => useSession());
    expect(r1.current).toBe(r2.current);
  });

  it('returns a UUID-shaped string', () => {
    const { result } = renderHook(() => useSession());
    expect(result.current).toMatch(
      /^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i,
    );
  });
});
