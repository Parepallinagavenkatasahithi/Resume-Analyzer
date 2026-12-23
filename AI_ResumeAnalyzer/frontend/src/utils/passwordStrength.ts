export interface PasswordStrengthResult {
  score: 0 | 1 | 2 | 3 | 4;
  label: 'Weak' | 'Fair' | 'Good' | 'Strong';
  valid: boolean;
  feedback: string[];
}

export function evaluateClientPasswordStrength(
  password: string,
  email?: string
): PasswordStrengthResult {
  const feedback: string[] = [];
  if (password.length < 8) {
    feedback.push('Use at least 8 characters.');
  }
  if (!/[A-Za-z]/.test(password)) {
    feedback.push('Include at least one letter.');
  }
  if (!/\d/.test(password)) {
    feedback.push('Include at least one number.');
  }
  if (email) {
    const localPart = email.split('@')[0]?.trim().toLowerCase();
    if (localPart && localPart.length >= 3 && password.toLowerCase().includes(localPart)) {
      feedback.push('Avoid using your email username.');
    }
  }

  let points = 0;
  if (password.length >= 8) points += 1;
  if (password.length >= 12) points += 1;
  if (/[a-z]/.test(password) && /[A-Z]/.test(password)) points += 1;
  if (/\d/.test(password) && /[^A-Za-z0-9]/.test(password)) points += 1;

  const score = Math.min(4, points) as 0 | 1 | 2 | 3 | 4;
  const label: PasswordStrengthResult['label'] =
    score >= 4 ? 'Strong' : score === 3 ? 'Good' : score >= 2 ? 'Fair' : 'Weak';

  return {
    score,
    label,
    valid: feedback.length === 0,
    feedback,
  };
}
