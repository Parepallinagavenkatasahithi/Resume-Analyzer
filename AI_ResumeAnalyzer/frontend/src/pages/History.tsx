import React, { useEffect, useMemo, useState } from 'react';
import axios from 'axios';
import { useAuth } from '../context/AuthContext';
import { Trash2, Search, FileText, AlertCircle } from 'lucide-react';

export interface HistoryItem {
  id: number;
  title: string;
  score: number;
  created_at: string;
}

const API_BASE_URL =
  ((import.meta as unknown as { env?: Record<string, string> }).env?.VITE_API_URL ||
    'http://localhost:8000').replace(/\/+$/, '');

export function filterHistoryItems<T extends Pick<HistoryItem, 'title' | 'score'>>(
  items: T[],
  query: string
): T[] {
  const normalized = query.trim().toLowerCase();
  if (!normalized) return items;
  return items.filter(
    (item) =>
      item.title.toLowerCase().includes(normalized) ||
      String(item.score).includes(normalized)
  );
}

export default function History() {
  const [history, setHistory] = useState<HistoryItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [searchQuery, setSearchQuery] = useState('');
  const [errorMessage, setErrorMessage] = useState('');
  const [confirmDeleteId, setConfirmDeleteId] = useState<number | null>(null);
  const [deletingId, setDeletingId] = useState<number | null>(null);
  const { token } = useAuth();

  const fetchHistory = async () => {
    setErrorMessage('');
    try {
      const res = await axios.get(`${API_BASE_URL}/api/history`, {
        headers: { Authorization: `Bearer ${token}` },
      });
      setHistory(res.data);
    } catch {
      setErrorMessage('Unable to load analysis history. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (token) fetchHistory();
    else setLoading(false);
  }, [token]);

  const filteredHistory = useMemo(
    () => filterHistoryItems(history, searchQuery),
    [history, searchQuery]
  );

  const handleDelete = async (id: number) => {
    setDeletingId(id);
    setErrorMessage('');
    try {
      await axios.delete(`${API_BASE_URL}/api/history/${id}`, {
        headers: { Authorization: `Bearer ${token}` },
      });
      setHistory((prev) => prev.filter((item) => item.id !== id));
      setConfirmDeleteId(null);
    } catch {
      setErrorMessage('Failed to delete analysis. Please try again.');
    } finally {
      setDeletingId(null);
    }
  };

  return (
    <div className="max-w-6xl mx-auto space-y-6">
      <div className="flex flex-col sm:flex-row sm:justify-between sm:items-center gap-4 mb-6">
        <div>
          <h2 className="text-2xl font-bold text-[#18181B]">Analysis History</h2>
          <p className="text-[#71717A] mt-1">Review and manage your past resume analyses.</p>
        </div>
        <div className="relative">
          <Search
            className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400"
            size={16}
          />
          <input
            type="text"
            aria-label="Search resumes"
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            placeholder="Search resumes..."
            className="pl-9 pr-4 py-2 border border-[#E4E4E7] rounded-lg text-sm focus:ring-1 focus:ring-violet-500 focus:outline-none shadow-sm"
          />
        </div>
      </div>

      {errorMessage && (
        <div
          role="alert"
          className="p-4 bg-red-50 border border-red-200 text-red-700 rounded-lg text-sm flex items-center gap-2"
        >
          <AlertCircle size={18} className="flex-shrink-0" />
          <span>{errorMessage}</span>
        </div>
      )}

      <div className="bg-white border border-[#E4E4E7] rounded-xl shadow-sm overflow-hidden">
        {loading ? (
          <div className="p-12 text-center text-[#71717A]">Loading history...</div>
        ) : history.length === 0 ? (
          <div className="p-16 text-center flex flex-col items-center">
            <FileText size={48} className="text-[#E4E4E7] mb-4" />
            <h3 className="text-lg font-bold text-[#18181B]">No analyses yet</h3>
            <p className="text-[#71717A] text-sm mt-1">
              Head over to Analyze Resume to upload your first document.
            </p>
          </div>
        ) : filteredHistory.length === 0 ? (
          <div className="p-12 text-center text-[#71717A]">
            No analyses match &ldquo;{searchQuery}&rdquo;.
          </div>
        ) : (
          <table className="w-full text-left border-collapse">
            <thead>
              <tr className="bg-[#F8F7FC] border-b border-[#E4E4E7]">
                <th className="px-6 py-4 text-xs font-bold text-[#71717A] uppercase tracking-wider">
                  Document Name
                </th>
                <th className="px-6 py-4 text-xs font-bold text-[#71717A] uppercase tracking-wider">
                  Upload Date
                </th>
                <th className="px-6 py-4 text-xs font-bold text-[#71717A] uppercase tracking-wider">
                  ATS Score
                </th>
                <th className="px-6 py-4 text-xs font-bold text-[#71717A] uppercase tracking-wider text-right">
                  Actions
                </th>
              </tr>
            </thead>
            <tbody className="divide-y divide-[#E4E4E7]">
              {filteredHistory.map((item) => (
                <tr key={item.id} className="hover:bg-gray-50 transition-colors">
                  <td className="px-6 py-4 text-sm font-bold text-[#18181B]">{item.title}</td>
                  <td className="px-6 py-4 text-sm text-[#71717A]">
                    {new Date(item.created_at).toLocaleString()}
                  </td>
                  <td className="px-6 py-4">
                    <span className="bg-violet-50 text-violet-700 px-3 py-1 rounded-md text-sm font-bold border border-violet-100">
                      {item.score}/100
                    </span>
                  </td>
                  <td className="px-6 py-4 text-right">
                    {confirmDeleteId === item.id ? (
                      <div className="inline-flex items-center gap-2">
                        <button
                          onClick={() => handleDelete(item.id)}
                          disabled={deletingId === item.id}
                          className="px-2.5 py-1 text-xs font-bold text-white bg-red-600 hover:bg-red-700 rounded disabled:opacity-50"
                        >
                          {deletingId === item.id ? 'Deleting...' : 'Confirm'}
                        </button>
                        <button
                          onClick={() => setConfirmDeleteId(null)}
                          className="px-2.5 py-1 text-xs font-medium text-[#3F3F46] bg-gray-100 hover:bg-gray-200 rounded"
                        >
                          Cancel
                        </button>
                      </div>
                    ) : (
                      <button
                        onClick={() => setConfirmDeleteId(item.id)}
                        aria-label={`Delete ${item.title}`}
                        className="text-red-500 hover:text-red-700 p-2 rounded-md hover:bg-red-50 transition-colors"
                        title="Delete Analysis"
                      >
                        <Trash2 size={18} />
                      </button>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
    </div>
  );
}
