import React from 'react';

interface ProgressBarProps {
  value: number;
  label: string;
}

export const ProgressBar: React.FC<ProgressBarProps> = ({ value, label }) => {
  const clamped = Math.max(0, Math.min(100, Math.round(value)));
  const color = clamped >= 75 ? 'bg-emerald-500' : clamped >= 50 ? 'bg-amber-500' : 'bg-rose-500';
  return (
    <div className="space-y-1">
      <div className="flex justify-between text-xs font-medium text-slate-600">
        <span>{label}</span>
        <span>{clamped}%</span>
      </div>
      <div
        role="progressbar"
        aria-label={label}
        aria-valuenow={clamped}
        aria-valuemin={0}
        aria-valuemax={100}
        className="w-full h-2.5 bg-slate-200 rounded-full overflow-hidden"
      >
        <div className={`h-full transition-all ${color}`} style={{ width: `${clamped}%` }} />
      </div>
    </div>
  );
};
