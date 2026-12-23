import React, { createContext, useCallback, useContext, useState } from 'react';
import { X } from 'lucide-react';

export type ToastTone = 'success' | 'error' | 'info';

export interface ToastMessage {
  id: number;
  text: string;
  tone: ToastTone;
}

interface ToastContextValue {
  toasts: ToastMessage[];
  notify: (text: string, tone?: ToastTone, durationMs?: number) => number;
  dismiss: (id: number) => void;
}

const ToastContext = createContext<ToastContextValue>({
  toasts: [],
  notify: () => 0,
  dismiss: () => undefined,
});

export function getToastToneClasses(tone: ToastTone): string {
  if (tone === 'success') return 'bg-green-50 border-green-200 text-green-800';
  if (tone === 'error') return 'bg-red-50 border-red-200 text-red-800';
  return 'bg-violet-50 border-violet-200 text-violet-800';
}

export function ToastProvider({ children }: { children: React.ReactNode }) {
  const [toasts, setToasts] = useState<ToastMessage[]>([]);

  const dismiss = useCallback((id: number) => {
    setToasts((prev) => prev.filter((t) => t.id !== id));
  }, []);

  const notify = useCallback(
    (text: string, tone: ToastTone = 'info', durationMs: number = 4000) => {
      const id = Date.now() + Math.floor(Math.random() * 1000);
      setToasts((prev) => [...prev, { id, text, tone }]);
      if (durationMs > 0 && typeof window !== 'undefined') {
        window.setTimeout(() => dismiss(id), durationMs);
      }
      return id;
    },
    [dismiss]
  );

  return (
    <ToastContext.Provider value={{ toasts, notify, dismiss }}>
      {children}
      <div
        aria-live="polite"
        className="fixed bottom-4 right-4 z-50 flex flex-col gap-2 max-w-sm w-full pointer-events-none"
      >
        {toasts.map((toast) => (
          <div
            key={toast.id}
            role={toast.tone === 'error' ? 'alert' : 'status'}
            className={`pointer-events-auto flex items-center justify-between gap-3 px-4 py-3 rounded-lg border shadow-md text-sm font-medium ${getToastToneClasses(
              toast.tone
            )}`}
          >
            <span>{toast.text}</span>
            <button
              type="button"
              aria-label="Dismiss notification"
              onClick={() => dismiss(toast.id)}
              className="p-1 rounded hover:bg-black/5"
            >
              <X size={14} />
            </button>
          </div>
        ))}
      </div>
    </ToastContext.Provider>
  );
}

export const useToast = () => useContext(ToastContext);
