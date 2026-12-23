import { describe, it, expect } from 'vitest';
import { loadConfigFromFile } from 'vite';

describe('Vite build configuration', () => {
  it('loads vite.config.ts with manualChunks splitting enabled', async () => {
    const loaded = await loadConfigFromFile({ command: 'build', mode: 'production' });
    expect(loaded).not.toBeNull();
    const manualChunks = loaded?.config.build?.rollupOptions?.output;
    expect(manualChunks).toBeDefined();
    if (manualChunks && !Array.isArray(manualChunks) && typeof manualChunks.manualChunks === 'function') {
      const fn = manualChunks.manualChunks as (id: string) => string | undefined;
      expect(fn('/app/node_modules/react-dom/index.js')).toBe('react-vendor');
      expect(fn('/app/node_modules/recharts/es6/index.js')).toBe('charts-vendor');
      expect(fn('/app/node_modules/lucide-react/dist/esm/icons.js')).toBe('icons-vendor');
      expect(fn('/app/node_modules/axios/lib/axios.js')).toBe('http-vendor');
      expect(fn('/app/src/App.tsx')).toBeUndefined();
    }
  });
});
