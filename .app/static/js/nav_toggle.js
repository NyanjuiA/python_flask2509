const toggle = document.querySelector('.nav-toggle');
const navList = document.querySelector('.nav-list');

if (toggle && navList) {
  const setMenuState = (isOpen) => {
    toggle.setAttribute('aria-expanded', isOpen);
    toggle.setAttribute('aria-label', isOpen ? 'Close menu' : 'Open menu');
    navList.classList.toggle('open', isOpen);
    toggle.innerHTML = isOpen ? '<i class="bi bi-x-lg"></i>' : '<i class="bi bi-list"></i>';
  };

  toggle.addEventListener('click', () => {
    const isOpen = toggle.getAttribute('aria-expanded') === 'true';
    setMenuState(!isOpen);
  });

  navList.addEventListener('click', (event) => {
    if (event.target.closest('.nav-link')) {
      setMenuState(false);
    }
  });

  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape') {
      setMenuState(false);
    }
  });
}
