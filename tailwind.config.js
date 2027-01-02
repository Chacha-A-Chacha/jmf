// SPDX-FileCopyrightText: 2025-2026 Chacha Chacha, Chacha Technologies <https://chacha.ke>
// SPDX-License-Identifier: MIT
// Designed and developed by Chacha Technologies - https://chacha.ke
/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./app/templates/**/*.html",
    "./app/static/js/**/*.js",
    "./app/content.py"
  ],
  theme: {
    extend: {
      colors: {
        brand: { DEFAULT: "#293886", dark: "#1c2660", light: "#3d4fb0" },
        accent: { DEFAULT: "#F68C1E", dark: "#d9740b" },
        ink: { DEFAULT: "#0b0e1a", 800: "#121628", 700: "#1a1f36" },
      },
      fontFamily: {
        display: ["Sora", "ui-sans-serif", "system-ui", "sans-serif"],
        sans: ["ui-sans-serif", "system-ui", "-apple-system", "Segoe UI", "Roboto", "sans-serif"],
      },
    },
  },
  plugins: [
    require('@tailwindcss/forms'),
    require('@tailwindcss/aspect-ratio'),
  ],
}

// npx tailwindcss -i ./app/static/src/css/input.css -o ./app/static/src/css/output.css --minify
