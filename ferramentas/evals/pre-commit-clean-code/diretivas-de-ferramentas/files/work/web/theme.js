// save the theme
export function saveTheme(theme) {
  try {
    localStorage.setItem('theme', theme)
  } catch {
    // ignore
  }
}
