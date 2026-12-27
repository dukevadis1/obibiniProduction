const carouselImage = document.querySelector('.carousel-image');
const scenes = [
  ['Neighborhood PET collection', 'Illustration of neighborhood PET collection in Ghana'],
  ['Coastal cleanup on the Gulf of Guinea', 'Illustration of a coastal PET cleanup in Ghana'],
  ['Community collector and cargo tricycle', 'Illustration of a community recycling collector with a cargo tricycle'],
  ['Sorting PET together at a local hub', 'Illustration of people sorting PET at a community recycling hub'],
  ['School recycling day', 'Illustration of students collecting PET for recycling'],
  ['A neighborhood bottle drop-off point', 'Illustration of a neighborhood PET drop-off point'],
  ['Reusable sacks ready for collection', 'Illustration of PET collection sacks ready for pickup'],
  ['PET bales prepared for pickup', 'Illustration of baled PET ready for collection'],
  ['Sorting bottles on a shared worktable', 'Illustration of PET bottles being sorted at a worktable'],
  ['A collection tricycle on its route', 'Illustration of a recycling collection tricycle'],
  ['Keeping the coast clear of plastic', 'Illustration of volunteers collecting plastic along the Ghanaian coast'],
  ['Separate bottles, cleaner streams', 'Illustration of PET bottles being separated into recycling bins'],
  ['A community drop-off kiosk', 'Illustration of a community recycling drop-off kiosk'],
  ['Students bring PET in for sorting', 'Illustration of students bringing PET bottles to be sorted'],
  ['Collecting PET along an urban street', 'Illustration of PET collection along a Ghanaian urban street'],
  ['Bottles move along a sorting line', 'Illustration of PET bottles on a recycling sorting line'],
  ['Neatly stacked PET bales', 'Illustration of stacked PET recycling bales'],
  ['Crates gathered at a market collection point', 'Illustration of PET crates at a community market collection point'],
  ['A riverside cleanup with neighbors', 'Illustration of neighbors collecting plastic beside a river'],
  ['Working together for a circular future', 'Illustration of community PET recycling and collection'],
];
const carouselTitle = document.querySelector('#scene-title');
const carouselCount = document.querySelector('#scene-count');
const carouselDots = document.querySelector('.carousel-dots');
const carouselProgress = document.querySelector('.carousel-progress span');
const carouselPause = document.querySelector('.carousel-pause');

if (carouselImage && carouselDots && carouselTitle && carouselCount) {
  const sceneDirectory = carouselImage.getAttribute('src').replace(/scene-\d{2}\.svg$/, '');
  let slides = [...carouselDots.querySelectorAll('.carousel-dot')].map((dot) => ({
    image: dot.dataset.image,
    title: dot.dataset.title,
    alt: dot.dataset.alt,
    credit: dot.dataset.credit,
    modification: dot.dataset.modification,
    source: dot.dataset.source,
    license: dot.dataset.license,
    licenseUrl: dot.dataset.licenseUrl,
    focusX: dot.dataset.focusX,
    focusY: dot.dataset.focusY,
  }));

  if (!slides.length) {
    slides = scenes.map(([title, alt], index) => ({
      image: `${sceneDirectory}scene-${String(index + 1).padStart(2, '0')}.svg`,
      title,
      alt,
    }));
    slides.forEach((slide, index) => {
      const dot = document.createElement('button');
      dot.className = 'carousel-dot';
      dot.type = 'button';
      dot.setAttribute('aria-label', `Show illustration ${index + 1}: ${slide.title}`);
      dot.setAttribute('aria-current', String(index === 0));
      carouselDots.append(dot);
    });
  }

  const carouselCredit = document.querySelector('#scene-credit');
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  let activeScene = 0;
  let autoplayTimer;
  let autoplayEnabled = !reducedMotion.matches;

  function updateCredit(slide) {
    if (!carouselCredit) return;
    carouselCredit.replaceChildren();
    if (slide.source) {
      const sourceLink = document.createElement('a');
      sourceLink.href = slide.source;
      sourceLink.target = '_blank';
      sourceLink.rel = 'noopener noreferrer';
      sourceLink.textContent = slide.source.split('/').pop()
        .replace(/^File:/, '')
        .replace(/%27/gi, "'")
        .replace(/_/g, ' ')
        .replace(/\.(jpe?g|png)$/i, '');
      carouselCredit.append(sourceLink);
    }
    if (slide.credit) {
      if (carouselCredit.childNodes.length) carouselCredit.append(document.createTextNode(' · '));
      carouselCredit.append(document.createTextNode(`by ${slide.credit}`));
    }
    if (slide.modification) {
      if (carouselCredit.childNodes.length) carouselCredit.append(document.createTextNode(' · '));
      carouselCredit.append(document.createTextNode(slide.modification));
    }
    if (slide.license && slide.licenseUrl) {
      if (carouselCredit.childNodes.length) carouselCredit.append(document.createTextNode(' · '));
      const licenseLink = document.createElement('a');
      licenseLink.href = slide.licenseUrl;
      licenseLink.target = '_blank';
      licenseLink.rel = 'noopener noreferrer';
      licenseLink.textContent = slide.license;
      carouselCredit.append(licenseLink);
    }
  }

  function setCarouselScene(index) {
    activeScene = (index + slides.length) % slides.length;
    const slide = slides[activeScene];
    carouselImage.src = slide.image;
    carouselImage.alt = slide.alt;
    if (slide.focusX && slide.focusY) {
      carouselImage.style.objectPosition = `${slide.focusX}% ${slide.focusY}%`;
    }
    carouselTitle.textContent = slide.title;
    carouselCount.textContent = `${String(activeScene + 1).padStart(2, '0')} / ${slides.length}`;
    carouselDots.querySelectorAll('.carousel-dot').forEach((dot, dotIndex) => {
      dot.setAttribute('aria-current', String(dotIndex === activeScene));
    });
    updateCredit(slide);
    if (carouselProgress) {
      carouselProgress.classList.remove('running');
      if (autoplayEnabled) {
        void carouselProgress.offsetWidth;
        carouselProgress.classList.add('running');
      }
    }
  }

  function startCarousel() {
    window.clearInterval(autoplayTimer);
    carouselPause.setAttribute('aria-label', 'Pause slideshow');
    carouselPause.setAttribute('aria-pressed', 'false');
    carouselPause.querySelector('span').textContent = 'Ⅱ';
    autoplayEnabled = true;
    setCarouselScene(activeScene);
    autoplayTimer = window.setInterval(() => setCarouselScene(activeScene + 1), 6000);
  }

  function stopCarousel() {
    window.clearInterval(autoplayTimer);
    autoplayEnabled = false;
    if (carouselProgress) carouselProgress.classList.remove('running');
    carouselPause.setAttribute('aria-label', 'Start slideshow');
    carouselPause.setAttribute('aria-pressed', 'true');
    carouselPause.querySelector('span').textContent = '▶';
  }

  carouselDots.querySelectorAll('.carousel-dot').forEach((dot, index) => {
    dot.addEventListener('click', () => setCarouselScene(index));
  });
  document.querySelectorAll('.carousel-arrow')[0].addEventListener('click', () => setCarouselScene(activeScene - 1));
  document.querySelectorAll('.carousel-arrow')[1].addEventListener('click', () => setCarouselScene(activeScene + 1));
  carouselPause.addEventListener('click', () => {
    if (autoplayEnabled) stopCarousel();
    else startCarousel();
  });
  setCarouselScene(0);
  if (autoplayEnabled) startCarousel();
  else stopCarousel();
}

const menuToggle = document.querySelector('.menu-toggle');
const mainNav = document.querySelector('.main-nav');

menuToggle.addEventListener('click', () => {
  const expanded = menuToggle.getAttribute('aria-expanded') === 'true';
  menuToggle.setAttribute('aria-expanded', String(!expanded));
  menuToggle.setAttribute('aria-label', expanded ? 'Open navigation' : 'Close navigation');
  mainNav.classList.toggle('open', !expanded);
});

mainNav.querySelectorAll('a').forEach((link) => {
  link.addEventListener('click', () => {
    mainNav.classList.remove('open');
    menuToggle.setAttribute('aria-expanded', 'false');
    menuToggle.setAttribute('aria-label', 'Open navigation');
  });
});

document.querySelectorAll('[data-page-video-player]').forEach((player) => {
  const video = player.querySelector('[data-page-video]');
  const title = player.querySelector('[data-page-video-title]');
  const options = [...player.querySelectorAll('[data-page-video-option]')];

  options.forEach((option) => {
    option.addEventListener('click', () => {
      video.pause();
      video.src = option.dataset.videoSrc;
      video.setAttribute('aria-label', option.dataset.videoTitle);
      if (option.dataset.videoPoster) video.poster = option.dataset.videoPoster;
      else video.removeAttribute('poster');
      video.load();
      title.textContent = option.dataset.videoTitle;
      options.forEach((item) => item.setAttribute('aria-pressed', String(item === option)));
    });
  });
});

const scriptTabs = document.querySelectorAll('.script-tab');
const emailPanel = document.querySelector('#email-panel');
const callPanel = document.querySelector('#call-panel');
const copyButton = document.querySelector('.copy-button');
const copyLabel = document.querySelector('.copy-label');

scriptTabs.forEach((tab) => {
  tab.addEventListener('click', () => {
    const showEmail = tab.dataset.tab === 'email';
    scriptTabs.forEach((item) => {
      const active = item === tab;
      item.classList.toggle('active', active);
      item.setAttribute('aria-selected', String(active));
    });
    emailPanel.hidden = !showEmail;
    emailPanel.classList.toggle('hidden', !showEmail);
    callPanel.hidden = showEmail;
    callPanel.classList.toggle('hidden', showEmail);
    copyLabel.textContent = showEmail ? 'Copy email' : 'Copy call opener';
  });
});

if (copyButton && copyLabel && emailPanel && callPanel) {
  copyButton.addEventListener('click', async () => {
    const activePanel = emailPanel.hidden ? callPanel : emailPanel;
    const script = [...activePanel.querySelectorAll('p')].map((paragraph) => paragraph.textContent).join('\n\n');
    try {
      await navigator.clipboard.writeText(script);
      copyLabel.textContent = 'Copied';
      window.setTimeout(() => {
        copyLabel.textContent = emailPanel.hidden ? 'Copy call opener' : 'Copy email';
      }, 1800);
    } catch (error) {
      copyLabel.textContent = 'Copy unavailable';
      console.error('Could not copy the outreach script.', error);
    }
  });
}
