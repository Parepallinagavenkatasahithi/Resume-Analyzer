import { describe, it, expect } from 'vitest';
import { evaluateClientPasswordStrength } from '../utils/passwordStrength';

describe('Client password strength helper', () => {
  it('flags short, numeric-only, and email-matching passwords', () => {
    const weak = evaluateClientPasswordStrength('1234');
    expect(weak.valid).toBe(false);
    expect(weak.label).toBe('Weak');
    expect(weak.feedback.length).toBeGreaterThanOrEqual(2);

    const emailLike = evaluateClientPasswordStrength('AlicePass2026', 'alice@example.com');
    expect(emailLike.valid).toBe(false);
    expect(emailLike.feedback).toContain('Avoid using your email username.');
  });

  it('rates strong complex passwords accurately', () => {
    const strong = evaluateClientPasswordStrength('CorrectHorse99!', 'bob@example.com');
    expect(strong.valid).toBe(true);
    expect(strong.score).toBe(4);
    expect(strong.label).toBe('Strong');
    expect(strong.feedback).toEqual([]);
  });
});
