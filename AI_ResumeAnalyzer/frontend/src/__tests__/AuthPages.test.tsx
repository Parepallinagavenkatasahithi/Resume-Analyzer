import React from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { MemoryRouter } from 'react-router-dom';
import { describe, it, expect } from 'vitest';
import Login from '../pages/Login';
import Register, { validateRegistration } from '../pages/Register';

describe('Auth pages and validation', () => {
  it('validates registration fields before submission', () => {
    expect(validateRegistration('   ', 'a@b.com', 'password123', 'password123')).toBe(
      'Full name is required.'
    );
    expect(validateRegistration('Ada', 'invalid-email', 'password123', 'password123')).toBe(
      'Please enter a valid email address.'
    );
    expect(validateRegistration('Ada', 'ada@example.com', 'short', 'short')).toBe(
      'Password must be at least 8 characters.'
    );
    expect(validateRegistration('Ada', 'ada@example.com', 'password123', 'mismatch')).toBe(
      'Passwords do not match'
    );
    expect(validateRegistration('Ada', 'ada@example.com', 'password123', 'password123')).toBeNull();
  });

  it('renders accessible Login and Register forms', () => {
    const loginHtml = renderToStaticMarkup(
      <MemoryRouter>
        <Login />
      </MemoryRouter>
    );
    expect(loginHtml).toContain('Welcome back');
    expect(loginHtml).toContain('for="login-email"');

    const registerHtml = renderToStaticMarkup(
      <MemoryRouter>
        <Register />
      </MemoryRouter>
    );
    expect(registerHtml).toContain('Create an account');
    expect(registerHtml).toContain('for="reg-confirm-password"');
  });
});
