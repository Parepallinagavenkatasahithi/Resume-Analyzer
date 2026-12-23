import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export function resolveManualChunk(id: string): string | undefined {
  if (!id.includes('node_modules')) return undefined;
  if (id.includes('react-router') || id.includes('react-dom') || id.includes('/react/')) {
    return 'react-vendor';
  }
  if (id.includes('recharts')) {
    return 'charts-vendor';
  }
  if (id.includes('lucide-react')) {
    return 'icons-vendor';
  }
  if (id.includes('axios')) {
    return 'http-vendor';
  }
  return undefined;
}

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {
    port: 3000,
    host: true,
  },
  build: {
    sourcemap: false,
    rollupOptions: {
      output: {
        manualChunks: resolveManualChunk,
      },
    },
  },
});
