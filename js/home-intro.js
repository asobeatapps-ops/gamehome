(() => {
  const intro = document.querySelector('#home-intro');
  const trigger = intro.querySelector('.intro-trigger');
  const confetti = intro.querySelector('.intro-confetti');
  const listLink = document.querySelector('#game-list-link');
  const search = document.querySelector('#search');
  const games = document.querySelector('#games');
  const sections = [document.querySelector('#featured'), games];
  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  const seenKey = 'asobeat-home-intro-seen';
  let timeout;

  try {
    if (motion.matches || location.hash || sessionStorage.getItem(seenKey)) return;
    sessionStorage.setItem(seenKey, '1');
  } catch {
    return;
  }

  function reveal({ focusList = false } = {}) {
    if (intro.hidden) return;
    clearTimeout(timeout);
    const moveFocus = focusList && [trigger, document.body].includes(document.activeElement);
    intro.hidden = true;
    intro.classList.remove('is-bursting');
    for (const section of sections) section.hidden = false;
    listLink.textContent = 'ゲーム一覧';
    if (moveFocus) document.querySelector('#games-title').focus();
  }

  trigger.addEventListener('click', () => {
    if (intro.classList.contains('is-bursting')) return;
    if (motion.matches) {
      reveal({ focusList: true });
      return;
    }
    intro.classList.add('is-bursting');
    timeout = setTimeout(() => reveal({ focusList: true }), 520);
  });
  confetti.addEventListener('animationend', event => {
    if (event.animationName === 'intro-pop') reveal({ focusList: true });
  });

  listLink.addEventListener('click', () => reveal());
  search.addEventListener('focus', () => reveal());
  search.addEventListener('input', () => reveal());
  window.addEventListener('hashchange', () => reveal());
  window.addEventListener('pageshow', event => {
    if (event.persisted) reveal();
  });

  listLink.textContent = 'すぐゲーム一覧へ';
  intro.hidden = false;
  for (const section of sections) section.hidden = true;
})();
