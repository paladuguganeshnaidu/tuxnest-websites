(() => {
  'use strict';

  const root = document.documentElement;
  const body = document.body;
  const progress = document.querySelector('.scroll-progress');
  const menuButton = document.querySelector('.menu-toggle');
  const mobileMenu = document.querySelector('.mobile-menu');
  const route = document.querySelector('.route-transition');

  requestAnimationFrame(() => route?.classList.add('ready'));

  const updateScroll = () => {
    const max = Math.max(1, document.documentElement.scrollHeight - innerHeight);
    const pct = Math.min(1, Math.max(0, scrollY / max));
    if (progress) progress.style.transform = `scaleX(${pct})`;

    document.querySelectorAll('[data-parallax]').forEach((el) => {
      if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
      const rect = el.getBoundingClientRect();
      if (rect.bottom < 0 || rect.top > innerHeight) return;
      const speed = Number(el.dataset.parallax || 0.06);
      const offset = (rect.top + rect.height / 2 - innerHeight / 2) * speed;
      el.style.transform = `translate3d(0, ${offset.toFixed(2)}px, 0)`;
    });
  };

  updateScroll();
  addEventListener('scroll', updateScroll, { passive: true });
  addEventListener('resize', updateScroll);

  const observer = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      if (entry.isIntersecting) {
        entry.target.classList.add('in-view');
        observer.unobserve(entry.target);
      }
    }
  }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
  document.querySelectorAll('.reveal').forEach((el) => observer.observe(el));

  const closeMenu = () => {
    menuButton?.setAttribute('aria-expanded', 'false');
    mobileMenu?.classList.remove('open');
    body.style.overflow = '';
  };
  menuButton?.addEventListener('click', () => {
    const open = menuButton.getAttribute('aria-expanded') === 'true';
    menuButton.setAttribute('aria-expanded', String(!open));
    mobileMenu?.classList.toggle('open', !open);
    body.style.overflow = open ? '' : 'hidden';
  });
  mobileMenu?.querySelectorAll('a').forEach((a) => a.addEventListener('click', closeMenu));
  addEventListener('keydown', (event) => { if (event.key === 'Escape') closeMenu(); });

  // Hero image uses the repository source asset directly. This only moves the DOM element; pixels are not regenerated.
  const heroLogo = document.querySelector('.hero-logo');
  if (heroLogo && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const hero = heroLogo.closest('.hero');
    hero?.addEventListener('pointermove', (event) => {
      if (event.pointerType === 'touch') return;
      const rect = hero.getBoundingClientRect();
      const x = (event.clientX - rect.left) / rect.width - .5;
      const y = (event.clientY - rect.top) / rect.height - .5;
      heroLogo.animate([
        { transform: heroLogo.style.transform || 'translate3d(0,0,0)' },
        { transform: `translate3d(${(x * 9).toFixed(2)}px, ${(y * 7).toFixed(2)}px, 0)` }
      ], { duration: 750, fill: 'forwards', easing: 'cubic-bezier(.22,1,.36,1)' });
    });
  }

  document.querySelectorAll('a[href^="#"]').forEach((link) => {
    link.addEventListener('click', (event) => {
      const id = link.getAttribute('href').slice(1);
      const target = id && document.getElementById(id);
      if (!target) return;
      event.preventDefault();
      target.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
      history.replaceState(null, '', `#${id}`);
    });
  });

  // Keep local video lightweight: pause it when off-screen.
  const videos = document.querySelectorAll('video[autoplay]');
  if (videos.length) {
    const videoObserver = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        const video = entry.target;
        if (entry.isIntersecting) video.play().catch(() => {});
        else video.pause();
      });
    }, { threshold: 0.15 });
    videos.forEach((video) => videoObserver.observe(video));
  }
})();
