import React from 'react';
import { X } from 'lucide-react';

export type SkillChipTone = 'matched' | 'missing' | 'default';

interface SkillChipProps {
  label: string;
  tone?: SkillChipTone;
  selected?: boolean;
  onSelect?: (label: string) => void;
  onRemove?: (label: string) => void;
}

export function getSkillChipClasses(tone: SkillChipTone, selected: boolean): string {
  if (selected) {
    return 'bg-violet-600 text-white border-violet-600';
  }
  if (tone === 'matched') {
    return 'bg-green-50 text-green-700 border-green-200';
  }
  if (tone === 'missing') {
    return 'bg-orange-50 text-orange-800 border-orange-200';
  }
  return 'bg-violet-50 text-violet-700 border-violet-200';
}

export default function SkillChip({
  label,
  tone = 'default',
  selected = false,
  onSelect,
  onRemove,
}: SkillChipProps) {
  const classes = getSkillChipClasses(tone, selected);

  return (
    <span
      className={`inline-flex items-center gap-1.5 px-3 py-1 rounded-md border text-sm font-medium ${classes}`}
    >
      {onSelect ? (
        <button
          type="button"
          aria-pressed={selected}
          onClick={() => onSelect(label)}
          className="focus:outline-none hover:underline"
        >
          {label}
        </button>
      ) : (
        <span>{label}</span>
      )}
      {onRemove && (
        <button
          type="button"
          aria-label={`Remove ${label}`}
          onClick={() => onRemove(label)}
          className="p-0.5 rounded hover:bg-black/10"
        >
          <X size={12} />
        </button>
      )}
    </span>
  );
}
