import { defineConfig } from 'vite';

export default defineConfig({
  base: './',
  build: {
    outDir: '../preview/reactodia',
    emptyOutDir: true,
    license: true,
  },
});
