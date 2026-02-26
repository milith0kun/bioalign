/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          50: '#eff6ff',
          100: '#dbeafe',
          200: '#bfdbfe',
          300: '#93c5fd',
          400: '#60a5fa',
          500: '#3b82f6',
          600: '#2563eb',
          700: '#1d4ed8',
          800: '#1e40af',
          900: '#1e3a8a',
        },
        // Colors for alignment visualization
        match: '#4ade80',      // green-400
        conservative: '#fbbf24', // yellow-400
        mismatch: '#f87171',   // red-400
        gap: '#9ca3af',        // gray-400
      },
      fontFamily: {
        mono: ['Monaco', 'Courier New', 'monospace'],
      }
    },
  },
  plugins: [],
}
