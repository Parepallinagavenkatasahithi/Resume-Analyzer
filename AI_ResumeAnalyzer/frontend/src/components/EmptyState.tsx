import React from 'react';
import { FileText } from 'lucide-react';
import { Link } from 'react-router-dom';

interface EmptyStateProps {
  title: string;
  description: string;
  actionLabel?: string;
  actionTo?: string;
  onAction?: () => void;
  icon?: React.ReactNode;
}

export default function EmptyState({
  title,
  description,
  actionLabel,
  actionTo,
  onAction,
  icon,
}: EmptyStateProps) {
  return (
    <div className="bg-white border border-[#E4E4E7] rounded-xl p-12 text-center flex flex-col items-center space-y-3 shadow-sm">
      <div className="text-[#D4D4D8]">{icon ?? <FileText size={48} />}</div>
      <h3 className="text-lg font-bold text-[#18181B]">{title}</h3>
      <p className="text-sm text-[#71717A] max-w-md">{description}</p>
      {actionLabel && actionTo && (
        <Link
          to={actionTo}
          className="inline-block mt-2 px-4 py-2 bg-violet-600 hover:bg-violet-700 text-white text-sm font-medium rounded-lg transition-colors"
        >
          {actionLabel}
        </Link>
      )}
      {actionLabel && !actionTo && onAction && (
        <button
          type="button"
          onClick={onAction}
          className="mt-2 px-4 py-2 bg-violet-600 hover:bg-violet-700 text-white text-sm font-medium rounded-lg transition-colors"
        >
          {actionLabel}
        </button>
      )}
    </div>
  );
}
