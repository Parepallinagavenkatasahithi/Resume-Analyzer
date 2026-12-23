import React from 'react';

export type BadgeVariant = 'neutral' | 'violet' | 'success' | 'warning' | 'danger';

const VARIANT_CLASSES: Record<BadgeVariant, string> = {
  neutral: 'bg-[#F8F7FC] text-[#3F3F46] border-[#E4E4E7]',
  violet: 'bg-violet-50 text-violet-700 border-violet-200',
  success: 'bg-green-50 text-green-700 border-green-200',
  warning: 'bg-orange-50 text-orange-700 border-orange-200',
  danger: 'bg-red-50 text-red-700 border-red-200',
};

interface BadgeProps {
  children: React.ReactNode;
  variant?: BadgeVariant;
  className?: string;
}

export function getBadgeVariantClasses(variant: BadgeVariant): string {
  return VARIANT_CLASSES[variant] || VARIANT_CLASSES.neutral;
}

export default function Badge({
  children,
  variant = 'neutral',
  className = '',
}: BadgeProps) {
  return (
    <span
      className={`inline-flex items-center px-2.5 py-0.5 rounded-md text-xs font-semibold border ${getBadgeVariantClasses(
        variant
      )} ${className}`.trim()}
    >
      {children}
    </span>
  );
}
