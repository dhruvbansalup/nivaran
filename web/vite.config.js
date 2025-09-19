import { fileURLToPath, URL } from 'node:url'

import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import vueDevTools from 'vite-plugin-vue-devtools'

// https://vite.dev/config/
export default defineConfig({
  plugins: [
    vue(),
    vueDevTools(),
  ],
  resolve: {
    alias: {
      '@': fileURLToPath(new URL('./src', import.meta.url))
    },
  },
  server: {
    host: '0.0.0.0',
    port: parseInt(process.env.PORT) || 5173,
  },
  define: {
    // Make env variables available to the frontend
    __API_URL__: JSON.stringify(process.env.VITE_API_URL || 'http://localhost:5000'),
    __APP_NAME__: JSON.stringify(process.env.VITE_APP_NAME || 'Nivaran'),
  }
})
