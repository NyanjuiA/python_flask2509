const themeStorageKey = 'ds2509-theme';
const prefersLight = window.matchMedia('(prefers-color-scheme: light)');
let themeButton;

const getStoredTheme = () => localStorage.getItem(themeStorageKey);
const getPreferredTheme = () => getStoredTheme() || (prefersLight.matches ? 'light' : 'dark');

const applyTheme = (theme) => {
  document.body.classList.toggle('light-theme', theme === 'light');
  document.body.classList.toggle('dark-theme', theme === 'dark');
};

const updateThemeButton = (button, theme) => {
  const nextTheme = theme === 'light' ? 'dark' : 'light';
  button.setAttribute('aria-label', `Switch to ${nextTheme} mode`);
  button.setAttribute('title', `Switch to ${nextTheme} mode`);
  button.innerHTML = theme === 'light' ? '<i class="bi bi-moon-stars"></i>' : '<i class="bi bi-sun"></i>';
};

const currentTheme = getPreferredTheme();
applyTheme(currentTheme);

document.addEventListener('DOMContentLoaded', () => {
  const button = document.createElement('button');
  button.className = 'theme-toggle';
  button.type = 'button';
  themeButton = button;

  updateThemeButton(button, getPreferredTheme());
  document.body.appendChild(button);

  button.addEventListener('click', () => {
    const nextTheme = document.body.classList.contains('light-theme') ? 'dark' : 'light';
    localStorage.setItem(themeStorageKey, nextTheme);
    applyTheme(nextTheme);
    updateThemeButton(button, nextTheme);
  });
});

prefersLight.addEventListener('change', (event) => {
  if (!getStoredTheme()) {
    const nextTheme = event.matches ? 'light' : 'dark';
    applyTheme(nextTheme);

    if (themeButton) {
      updateThemeButton(themeButton, nextTheme);
    }
  }
});
