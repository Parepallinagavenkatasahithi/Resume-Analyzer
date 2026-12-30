import React from 'react';

interface PaginationControlsProps {
  page: number;
  totalPages: number;
  onPageChange: (next: number) => void;
}

export const PaginationControls: React.FC<PaginationControlsProps> = ({
  page,
  totalPages,
  onPageChange,
}) => (
  <nav aria-label="Pagination" className="flex items-center justify-between gap-4 text-sm">
    <button
      type="button"
      disabled={page <= 1}
      onClick={() => onPageChange(page - 1)}
      className="px-3 py-1.5 rounded border border-slate-300 disabled:opacity-40"
    >
      Previous
    </button>
    <span className="text-slate-600">
      Page {page} of {Math.max(1, totalPages)}
    </span>
    <button
      type="button"
      disabled={page >= totalPages}
      onClick={() => onPageChange(page + 1)}
      className="px-3 py-1.5 rounded border border-slate-300 disabled:opacity-40"
    >
      Next
    </button>
  </nav>
);
