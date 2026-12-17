(() => {
  'use strict';

  const body = document.body;
  const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Mobile navigation drawer
  const menuBtn = document.querySelector('[data-tn-menu-toggle]');
  const mobileNav = document.querySelector('[data-tn-mobile-menu]');

  const setMenuState = (open) => {
    if (!menuBtn || !mobileNav) return;
    menuBtn.setAttribute('aria-expanded', String(open));
    mobileNav.classList.toggle('hidden', !open);
    mobileNav.classList.toggle('flex', open);
    if (menuBtn.dataset.tnLabelToggle === 'true') {
      menuBtn.textContent = open ? 'Close' : 'Menu';
    }
  };

  if (menuBtn && mobileNav) {
    menuBtn.addEventListener('click', () => {
      const isOpen = menuBtn.getAttribute('aria-expanded') === 'true';
      setMenuState(!isOpen);
    });
    mobileNav.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', () => setMenuState(false));
    });
    document.addEventListener('keydown', (event) => {
      if (event.key === 'Escape') setMenuState(false);
    });
  }

  // Scroll progress bar
  const progress = document.querySelector('.tn-scroll-progress');
  const updateScroll = () => {
    if (!progress) return;
    const max = Math.max(1, document.documentElement.scrollHeight - innerHeight);
    const pct = Math.min(1, Math.max(0, scrollY / max));
    progress.style.transform = `scaleX(${pct})`;
  };
  if (progress) {
    updateScroll();
    addEventListener('scroll', updateScroll, { passive: true });
    addEventListener('resize', updateScroll);
  }

  // Reveal on scroll
  const revealEls = document.querySelectorAll('.tn-reveal');
  if (revealEls.length) {
    if (reducedMotion || !('IntersectionObserver' in window)) {
      revealEls.forEach((el) => el.classList.add('in-view'));
    } else {
      const observer = new IntersectionObserver(
        (entries) => {
          for (const entry of entries) {
            if (entry.isIntersecting) {
              entry.target.classList.add('in-view');
              observer.unobserve(entry.target);
            }
          }
        },
        { threshold: 0.1, rootMargin: '0px 0px -4% 0px' }
      );
      revealEls.forEach((el, idx) => {
        el.style.transitionDelay = `${Math.min(idx % 4, 3) * 60}ms`;
        observer.observe(el);
      });
    }
  }

  // Interactive Tabs (Workflow Modes & Compute Destinations)
  document.querySelectorAll('[data-tn-tabs]').forEach((group) => {
    const tabs = Array.from(group.querySelectorAll('[data-tn-tab]'));
    const panels = Array.from(group.querySelectorAll('[data-tn-panel]'));
    if (!tabs.length || !panels.length) return;

    const activate = (targetKey) => {
      tabs.forEach((tab) => {
        const active = tab.dataset.tnTab === targetKey;
        tab.setAttribute('aria-selected', String(active));
        tab.classList.toggle('bg-zinc-900', active);
        tab.classList.toggle('text-white', active);
        tab.classList.toggle('shadow-xs', active);
        tab.classList.toggle('bg-white', !active);
        tab.classList.toggle('text-zinc-600', !active);
        tab.classList.toggle('hover:text-zinc-950', !active);
      });
      panels.forEach((panel) => {
        const active = panel.dataset.tnPanel === targetKey;
        panel.classList.toggle('hidden', !active);
      });
    };

    tabs.forEach((tab) => {
      tab.addEventListener('click', () => activate(tab.dataset.tnTab));
    });
  });

  // Smooth anchor scrolling
  document.querySelectorAll('a[href^="#"]').forEach((link) => {
    link.addEventListener('click', (event) => {
      const id = link.getAttribute('href').slice(1);
      const target = id && document.getElementById(id);
      if (!target) return;
      event.preventDefault();
      target.scrollIntoView({
        behavior: reducedMotion ? 'auto' : 'smooth',
        block: 'start',
      });
      history.replaceState(null, '', `#${id}`);
    });
  });

  // Interactive YouTube demo facade (loads iframe on user click to prevent blank black blocks)
  document.querySelectorAll('[data-tn-video-box]').forEach((box) => {
    const trigger = box.querySelector('[data-tn-play-video]');
    const embedBase = box.dataset.tnEmbed;
    if (!trigger || !embedBase) return;
    trigger.addEventListener('click', () => {
      const sep = embedBase.includes('?') ? '&' : '?';
      const iframe = document.createElement('iframe');
      iframe.className = 'h-full w-full border-0';
      iframe.src = `${embedBase}${sep}autoplay=1`;
      iframe.title = 'TuxNest Working Demo and Intro Video';
      iframe.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';
      iframe.referrerPolicy = 'strict-origin-when-cross-origin';
      iframe.allowFullscreen = true;
      box.innerHTML = '';
      box.appendChild(iframe);
    });
  });

  // Lightweight autoplay video pause when off-screen
  const videos = document.querySelectorAll('video[autoplay]');
  if (videos.length && 'IntersectionObserver' in window) {
    const videoObserver = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          const video = entry.target;
          if (entry.isIntersecting) video.play().catch(() => {});
          else video.pause();
        });
      },
      { threshold: 0.15 }
    );
    videos.forEach((video) => videoObserver.observe(video));
  }
})();
