import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import cssInjectedByJs from 'vite-plugin-css-injected-by-js';

export default defineConfig({
  plugins: [react(), cssInjectedByJs()],
  define: {
    'process.env.NODE_ENV': '"production"',
  },
  publicDir: 'public',
  server: {
    fs: { allow: ['.'] },
  },
  build: {
    lib: {
      entry: 'src/main.tsx',
      name: 'EnlightCloudWidget',
      fileName: () => 'enlightcloud-widget.js',
      formats: ['iife'],
    },
    rollupOptions: {
      // Bundle everything — no externals
      external: [],
    },
    target: 'es2020',
    cssCodeSplit: false,
    minify: true,
  },
  test: {
    globals: true,
    environment: 'jsdom',
    setupFiles: ['src/__tests__/setup.ts'],
  },
});
