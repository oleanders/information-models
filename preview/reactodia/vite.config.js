import { defineConfig } from 'vite';

export default defineConfig({
  base: './',
  build: {
    outDir: '../../public/reactodia',
    emptyOutDir: true,
    license: true,
  },
});
