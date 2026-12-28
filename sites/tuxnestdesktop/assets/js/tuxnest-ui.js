(() => {
  'use strict';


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
    mobileNav.id ||= 'tn-mobile-links';
    menuBtn.setAttribute('aria-controls', mobileNav.id);
    menuBtn.addEventListener('click', () => {
      const isOpen = menuBtn.getAttribute('aria-expanded') === 'true';
      setMenuState(!isOpen);
    });
    mobileNav.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', () => setMenuState(false));
    });
    document.addEventListener('keydown', (event) => {
      if (event.key === 'Escape' && menuBtn.getAttribute('aria-expanded') === 'true') {
        setMenuState(false);
        menuBtn.focus();
      }
    });
  }

  document.addEventListener('click', (event) => {
    if (menuBtn?.getAttribute('aria-expanded') === 'true' && !menuBtn.contains(event.target)
      && !mobileNav.contains(event.target)) setMenuState(false);
  });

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
  document.querySelectorAll('[data-tn-tabs]').forEach((group, groupIndex) => {
    const tabs = Array.from(group.querySelectorAll('[data-tn-tab]'));
    const panels = Array.from(group.querySelectorAll('[data-tn-panel]'));
    if (!tabs.length || !panels.length) return;

    const activate = (targetKey) => {
      tabs.forEach((tab) => {
        const active = tab.dataset.tnTab === targetKey;
        tab.setAttribute('aria-selected', String(active));
        tab.tabIndex = active ? 0 : -1;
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

    tabs.forEach((tab, index) => {
      const panel = panels.find((item) => item.dataset.tnPanel === tab.dataset.tnTab);
      if (!panel) return;
      tab.id ||= `mode-${groupIndex}-${index}`;
      panel.id ||= `${tab.id}-panel`;
      tab.setAttribute('aria-controls', panel.id);
      panel.setAttribute('role', 'tabpanel');
      panel.setAttribute('aria-labelledby', tab.id);
      panel.tabIndex = 0;
      tab.addEventListener('click', () => activate(tab.dataset.tnTab));
      tab.addEventListener('keydown', (event) => {
        const next = {
          ArrowLeft: (index + tabs.length - 1) % tabs.length,
          ArrowRight: (index + 1) % tabs.length,
          Home: 0, End: tabs.length - 1,
        }[event.key];
        if (!Number.isInteger(next)) return;
        event.preventDefault();
        activate(tabs[next].dataset.tnTab);
        tabs[next].focus();
      });
    });
    activate((tabs.find((tab) => tab.getAttribute('aria-selected') === 'true') || tabs[0]).dataset.tnTab);
  });

  // Give the existing product icons useful destinations.
  const shortcuts = {
    tuxnest: ['/platform/', 'https://tuxnestdesktop.pages.dev/', 'https://tuxnestforvscode.pages.dev/',
      'https://tuxnestssh.pages.dev/', 'https://tuxnestlinux.pages.dev/'],
    tuxnestdesktop: ['/product/', '/download/', '/gpu-utilization/', '/guides/', '/privacy/'],
    tuxnestforvscode: ['/download/', '/docs/agent/', '/docs/models/', '/docs/security/', '/models/'],
    tuxnestssh: ['/platforms/', '/platforms/', '/platforms/', '/gpu-sizing/', '/startups/'],
    tuxnestlinux: ['/features/', '/local-ai-agent/', '/hardware/', '/how-it-works/', '/developers/'],
  };
  const canonical = document.querySelector('link[rel=canonical]');
  const host = canonical && new URL(canonical.href).hostname;
  const paths = shortcuts[host?.split('.')[0]];
  document.querySelectorAll('h1.mt-7 ~ .mt-6 > div[title]').forEach((icon, i) => {
    if (!paths?.[i]) return;
    const link = document.createElement('a');
    link.href = paths[i];
    link.className = 'tn-shortcut';
    link.title = icon.title;
    link.setAttribute('aria-label', icon.title);
    icon.replaceWith(link);
    link.append(icon);
  });

  // Search uses the local index only. No search terms leave the browser.
  if (menuBtn && typeof HTMLDialogElement !== 'undefined') {
    const trigger = document.createElement('button');
    trigger.type = 'button';
    trigger.className = 'tn-find';
    trigger.title = 'Search TuxNest (Ctrl or ⌘ K)';
    trigger.setAttribute('aria-label', 'Search TuxNest');
    trigger.setAttribute('aria-haspopup', 'dialog');
    trigger.innerHTML = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="10" cy="10" r="7"/><path d="m15 15 6 6"/></svg>';
    menuBtn.before(trigger);
    const dialog = document.createElement('dialog');
    dialog.className = 'tn-search';
    dialog.setAttribute('aria-label', 'Search all TuxNest sites');
    dialog.innerHTML = `
      <form method="dialog">
        <input type="search" placeholder="Search TuxNest" aria-label="Search pages" autocomplete="off" autofocus>
        <button type="submit" aria-label="Close search">Esc</button>
      </form>
      <div class="tn-options">
        <select aria-label="Filter by product"><option value="">All products</option></select>
        <p role="status"></p>
      </div>
      <div class="tn-results"></div>`;
    document.body.append(dialog);
    const input = dialog.querySelector('input');
    const product = dialog.querySelector('select');
    const status = dialog.querySelector('[role="status"]');
    const results = dialog.querySelector('.tn-results');
    let pages;
    let loading = false;

    function render() {
      if (!pages) return;
      const terms = input.value.toLowerCase().trim().split(/\s+/);
      const matches = pages.filter(([label, title, url]) => {
        const keywords = (label + ' ' + title + ' ' + new URL(url).pathname).toLowerCase();
        return (!product.value || product.value === label) && terms.every((term) => keywords.includes(term));
      });
      status.textContent = matches.length ? `${matches.length} ${matches.length === 1 ? 'page' : 'pages'}` : 'No matches';
      results.replaceChildren();
      if (!matches.length) results.textContent = 'Try a different product or a shorter search.';
      for (const [label, title, url] of matches) {
        const link = document.createElement('a');
        const dest = new URL(url);
        link.href = dest.hostname === host ? dest.pathname : url;
        const tag = document.createElement('small');
        tag.textContent = label;
        link.append(tag, document.createTextNode(title));
        results.append(link);
      }
      results.scrollTop = 0;
    }

    async function openSearch() {
      setMenuState(false);
      dialog.showModal();
      input.select();
      if (pages || loading) return;
      loading = true;
      status.textContent = 'Loading pages…';
      try {
        const response = await fetch('/assets/page-index.json');
        if (!response.ok) throw Error('Page index unavailable');
        pages = await response.json();
        for (const label of new Set(pages.map(([name]) => name))) {
          product.add(new Option(label, label));
        }
        const current = pages.find(([, , url]) => new URL(url).hostname === host);
        if (current && current[0] !== 'Ecosystem') product.value = current[0];
        render();
      } catch {
        status.textContent = 'Search unavailable. Reopen to retry.';
      } finally {
        loading = false;
      }
    }
    trigger.addEventListener('click', openSearch);
    input.addEventListener('input', render);
    product.addEventListener('change', render);
    input.addEventListener('keydown', (event) => {
      if (event.key === 'Enter' && !event.isComposing) {
        event.preventDefault();
        results.querySelector('a')?.click();
      }
    });
    dialog.addEventListener('keydown', (event) => {
      if (!['ArrowUp', 'ArrowDown'].includes(event.key) || event.target === product) return;
      event.preventDefault();
      const down = event.key === 'ArrowDown';
      const current = event.target.closest('a');
      const next = current ? (down ? current.nextElementSibling : current.previousElementSibling)
        : (down ? results.firstElementChild : results.lastElementChild);
      (next || input).focus();
    });
    dialog.addEventListener('click', (event) => {
      if (event.target === dialog || event.target.closest('a')) dialog.close();
    });
    document.addEventListener('keydown', (event) => {
      if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === 'k') {
        event.preventDefault();
        if (dialog.open) dialog.close();
        else openSearch();
      }
    });
  }

  // Smooth anchor scrolling
  document.querySelectorAll('a[href^="#"]').forEach((link) => {
    link.addEventListener('click', (event) => {
      const id = link.getAttribute('href').slice(1);
      const target = id && document.getElementById(id);
      if (!target) return;
      event.preventDefault();
      if (!target.hasAttribute('tabindex') && !target.matches('a, button, input, select, textarea')) {
        target.tabIndex = -1;
      }
      target.focus({ preventScroll: true });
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
