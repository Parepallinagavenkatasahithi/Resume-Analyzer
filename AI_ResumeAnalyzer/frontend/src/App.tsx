import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate, Link } from 'react-router-dom';
import { AuthProvider, useAuth } from './context/AuthContext';
import ErrorBoundary from './components/ErrorBoundary';
import Login from './pages/Login';
import Register from './pages/Register';
import Layout from './layouts/Layout';
import Dashboard from './pages/Dashboard';
import Analyze from './pages/Analyze';
import JobMatcher from './pages/JobMatcher';
import Skills from './pages/Skills';
import Recommendations from './pages/Recommendations';
import History from './pages/History';
import Settings from './pages/Settings';

const ProtectedRoute = ({ children }: { children: React.ReactNode }) => {
  const { isAuthenticated, loading } = useAuth();
  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-[#F8F7FC] text-[#71717A]">
        Loading...
      </div>
    );
  }
  if (!isAuthenticated) return <Navigate to="/login" replace />;
  return <>{children}</>;
};

export function NotFound() {
  return (
    <div className="min-h-screen bg-[#F8F7FC] flex items-center justify-center p-6">
      <div className="max-w-md w-full bg-white border border-[#E4E4E7] rounded-xl p-8 text-center shadow-sm space-y-3">
        <p className="text-sm font-bold uppercase tracking-wider text-violet-600">404</p>
        <h2 className="text-2xl font-bold text-[#18181B]">Page not found</h2>
        <p className="text-sm text-[#71717A]">
          The page you requested does not exist or has moved.
        </p>
        <Link
          to="/dashboard"
          className="inline-block mt-2 px-4 py-2 bg-violet-600 hover:bg-violet-700 text-white text-sm font-medium rounded-lg"
        >
          Back to Dashboard
        </Link>
      </div>
    </div>
  );
}

function App() {
  return (
    <ErrorBoundary>
      <AuthProvider>
        <Router>
          <Routes>
            <Route path="/login" element={<Login />} />
            <Route path="/register" element={<Register />} />
            <Route
              path="/"
              element={
                <ProtectedRoute>
                  <Layout />
                </ProtectedRoute>
              }
            >
              <Route index element={<Navigate to="/dashboard" replace />} />
              <Route path="dashboard" element={<Dashboard />} />
              <Route path="analyze" element={<Analyze />} />
              <Route path="job-matcher" element={<JobMatcher />} />
              <Route path="skills" element={<Skills />} />
              <Route path="recommendations" element={<Recommendations />} />
              <Route path="history" element={<History />} />
              <Route path="settings" element={<Settings />} />
            </Route>
            <Route path="*" element={<NotFound />} />
          </Routes>
        </Router>
      </AuthProvider>
    </ErrorBoundary>
  );
}

export default App;
