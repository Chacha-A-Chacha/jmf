// SPDX-FileCopyrightText: 2025-2026 Chacha Chacha, Chacha Technologies <https://chacha.ke>
// SPDX-License-Identifier: MIT
// Designed and developed by Chacha Technologies - https://chacha.ke
/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./app/templates/**/*.html",
    "./app/static/src/**/*.js"
  ],
  theme: {
    extend: {},
  },
  plugins: [
    require('@tailwindcss/forms'),
    require('@tailwindcss/aspect-ratio'),
    require("flowbite/plugin")
  ],
}

// npx tailwindcss -i ./app/static/src/css/input.css -o ./app/static/src/css/output.css --watch
