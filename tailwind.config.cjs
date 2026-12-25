/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ['./index.html'],
  theme: {
    extend: {
      colors: {
        'deep-black': '#111111',
        'luxury-dark': '#050505',
        'clean-white': '#FFFFFF',
        'ocean-blue': '#0A2342',
        'soft-gray': '#F5F5F7',
        'accent-gold': '#C5A059',
      },
      fontFamily: {
        serif: ['"Playfair Display"', 'serif'],
        sans: ['"Montserrat"', 'sans-serif'],
      }
    }
  },
  plugins: [],
};
