import React, { Component, ErrorInfo, ReactNode } from 'react';

interface ErrorBoundaryProps {
  children: ReactNode;
}

interface ErrorBoundaryState {
  hasError: boolean;
  errorMessage: string;
}

export default class ErrorBoundary extends Component<ErrorBoundaryProps, ErrorBoundaryState> {
  constructor(props: ErrorBoundaryProps) {
    super(props);
    this.state = { hasError: false, errorMessage: '' };
  }

  static getDerivedStateFromError(error: Error): ErrorBoundaryState {
    return {
      hasError: true,
      errorMessage: error.message || 'An unexpected application error occurred.',
    };
  }

  componentDidCatch(error: Error, info: ErrorInfo) {
    console.error('Uncaught UI error:', error, info);
  }

  handleReset = () => {
    this.setState({ hasError: false, errorMessage: '' });
  };

  render() {
    if (this.state.hasError) {
      return (
        <div
          role="alert"
          className="min-h-screen bg-[#F8F7FC] flex items-center justify-center p-6"
        >
          <div className="max-w-md w-full bg-white border border-[#E4E4E7] rounded-xl p-8 text-center shadow-sm space-y-4">
            <h2 className="text-xl font-bold text-[#18181B]">Something went wrong</h2>
            <p className="text-sm text-[#71717A]">{this.state.errorMessage}</p>
            <div className="flex justify-center gap-3 pt-2">
              <button
                type="button"
                onClick={this.handleReset}
                className="px-4 py-2 bg-violet-600 hover:bg-violet-700 text-white text-sm font-medium rounded-lg"
              >
                Try again
              </button>
              <button
                type="button"
                onClick={() => window.location.assign('/dashboard')}
                className="px-4 py-2 border border-[#E4E4E7] text-sm font-medium text-[#3F3F46] rounded-lg hover:bg-gray-50"
              >
                Go to Dashboard
              </button>
            </div>
          </div>
        </div>
      );
    }

    return this.props.children;
  }
}
