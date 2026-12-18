document.getElementById('year').textContent = new Date().getFullYear();

const bar = document.querySelector('.progress');
const nav = document.querySelector('.nav');
const navLinks = Array.from(nav.querySelectorAll('nav a[href^="#"]'));
const sections = Array.from(document.querySelectorAll('main section[id]'));
let ticking = false;

function updateActiveSection() {
  const threshold = nav.getBoundingClientRect().bottom + 24;
  let activeSection = null;

  sections.forEach((section) => {
    if (section.getBoundingClientRect().top <= threshold) activeSection = section;
  });
  if (window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 1) {
    activeSection = sections[sections.length - 1] || null;
  }

  navLinks.forEach((link) => {
    if (activeSection && link.getAttribute('href') === `#${activeSection.id}`) {
      link.setAttribute('aria-current', 'location');
    } else {
      link.removeAttribute('aria-current');
    }
  });
}

function updateProgress() {
  const y = scrollY;
  const max = document.documentElement.scrollHeight - innerHeight;
  bar.style.transform = `scaleX(${max > 0 ? y / max : 0})`;
  updateActiveSection();
  ticking = false;
}
addEventListener('scroll', () => {
  if (ticking) return;
  ticking = true;
  requestAnimationFrame(updateProgress);
}, { passive: true });
addEventListener('resize', updateActiveSection, { passive: true });
updateProgress();
