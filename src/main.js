// ===== Hash Routing =====
const VALID_CATEGORIES = ['css', 'docker', 'git', 'http', 'redis', 'regex', 'sql'];

function getCategoryFromHash() {
  const hash = window.location.hash;
  const match = hash.match(/^#\/category\/(\w+)$/);
  if (match && VALID_CATEGORIES.includes(match[1])) {
    return match[1];
  }
  return 'all';
}

function syncTabUI(category) {
  document.querySelectorAll('.tab').forEach(t => {
    t.classList.toggle('active', t.dataset.category === category);
  });
}

document.addEventListener('DOMContentLoaded', () => {
  const searchInput = document.getElementById('searchInput');
  const tabs = document.querySelectorAll('.tab');
  const cards = document.querySelectorAll('.cheatsheet-card');
  const cheatItems = document.querySelectorAll('.cheat-item');

  let activeCategory = getCategoryFromHash();
  syncTabUI(activeCategory);

  // Apply initial hash category
  if (activeCategory !== 'all') {
    cards.forEach(card => {
      card.classList.toggle('hidden', card.dataset.category !== activeCategory);
    });
  }

  // Tab switching
  tabs.forEach(tab => {
    tab.addEventListener('click', () => {
      activeCategory = tab.dataset.category;

      tabs.forEach(t => t.classList.remove('active'));
      tab.classList.add('active');

      if (activeCategory === 'all') {
        cards.forEach(card => card.classList.remove('hidden'));
      } else {
        cards.forEach(card => {
          card.classList.toggle('hidden', card.dataset.category !== activeCategory);
        });
      }

      // Update hash
      if (activeCategory === 'all') {
        history.replaceState(null, '', window.location.pathname + window.location.search);
      } else {
        history.replaceState(null, '', `#/category/${activeCategory}`);
      }

      // Re-filter search if there's a search term
      if (searchInput.value.trim()) {
        filterItems(searchInput.value.trim());
      }
    });
  });

  // Search
  searchInput.addEventListener('input', (e) => {
    const term = e.target.value.trim().toLowerCase();
    filterItems(term);
  });

  function filterItems(term) {
    let visibleCount = 0;

    cheatItems.forEach(item => {
      const keywords = item.dataset.keywords || '';
      const cmd = item.querySelector('.cmd')?.textContent || '';
      const desc = item.querySelector('.desc')?.textContent || '';

      const matches = !term ||
        cmd.toLowerCase().includes(term) ||
        desc.toLowerCase().includes(term) ||
        keywords.toLowerCase().includes(term);

      item.classList.toggle('hidden', !matches);
      if (matches) visibleCount++;
    });

    // Show/hide empty state
    const emptyState = document.querySelector('.no-results') || createEmptyState();
    const totalVisible = Array.from(cheatItems).filter(i => !i.classList.contains('hidden')).length;
    emptyState.classList.toggle('visible', totalVisible === 0 && term !== '');
  }

  function createEmptyState() {
    const el = document.createElement('div');
    el.className = 'no-results';
    el.textContent = '未找到匹配的命令';
    document.getElementById('cheatsheetGrid').appendChild(el);
    return el;
  }

  // Copy functionality
  document.addEventListener('click', async (e) => {
    const btn = e.target.closest('.copy-btn');
    if (!btn) return;

    const copyText = btn.dataset.copy;
    if (!copyText) return;

    try {
      await navigator.clipboard.writeText(copyText);
      btn.classList.add('copied');
      setTimeout(() => btn.classList.remove('copied'), 1500);
    } catch (err) {
      // Fallback
      const textarea = document.createElement('textarea');
      textarea.value = copyText;
      textarea.style.position = 'fixed';
      textarea.style.opacity = '0';
      document.body.appendChild(textarea);
      textarea.select();
      document.execCommand('copy');
      document.body.removeChild(textarea);
      btn.classList.add('copied');
      setTimeout(() => btn.classList.remove('copied'), 1500);
    }
  });

  // Keyboard shortcut for search
  document.addEventListener('keydown', (e) => {
    if (e.key === '/' && document.activeElement !== searchInput) {
      e.preventDefault();
      searchInput.focus();
    }
    if (e.key === 'Escape' && document.activeElement === searchInput) {
      searchInput.value = '';
      searchInput.blur();
      filterItems('');
      // Reset tabs
      tabs.forEach(t => t.classList.remove('active'));
      document.querySelector('.tab[data-category="all"]').classList.add('active');
      activeCategory = 'all';
      cards.forEach(card => card.classList.remove('hidden'));
      history.replaceState(null, '', window.location.pathname + window.location.search);
    }
  });

  // Hash change listener
  window.addEventListener('hashchange', () => {
    const cat = getCategoryFromHash();
    activeCategory = cat;
    syncTabUI(cat);
    if (activeCategory === 'all') {
      cards.forEach(card => card.classList.remove('hidden'));
    } else {
      cards.forEach(card => {
        card.classList.toggle('hidden', card.dataset.category !== activeCategory);
      });
    }
  });
});
