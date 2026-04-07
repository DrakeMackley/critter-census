import { sveltekit } from '@sveltejs/kit/vite';
import { defineConfig } from 'vite';

export default defineConfig({
  plugins: [sveltekit()],
  build: {
    // Enforce perf budget from spec §2.2
    chunkSizeWarningLimit: 250
  }
});
