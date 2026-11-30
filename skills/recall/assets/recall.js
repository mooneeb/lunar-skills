// Recall outline behavior: confidence before reveal, scoring after reveal,
// a review schedule for each prompt, filters, and results export.
// Saves state in localStorage under "recall:<data-recall-id>".
(() => {
  const root = document.documentElement;
  const KEY = 'recall:' + (root.dataset.recallId || location.pathname);
  const EXAM = root.dataset.examDate || '';
  const STEPS = [1, 3, 7, 21, 30];
  const CONFIDENCE = ['sure', 'unsure', 'guess'];
  const SCORES = ['right', 'partly', 'wrong'];

  const localDate = (d) => d.toLocaleDateString('en-CA');
  const today = () => localDate(new Date());
  const addDays = (date, n) => {
    const d = new Date(date + 'T00:00:00');
    d.setDate(d.getDate() + n);
    return localDate(d);
  };
  const daysBetween = (a, b) =>
    Math.round((new Date(b + 'T00:00:00') - new Date(a + 'T00:00:00')) / 86400000);

  const load = () => {
    try {
      return JSON.parse(localStorage.getItem(KEY)) || { prompts: {}, cold: {} };
    } catch {
      return { prompts: {}, cold: {} };
    }
  };
  const state = load();
  const save = () => localStorage.setItem(KEY, JSON.stringify(state));
  const history = (id) => state.prompts[id] || [];

  // A wrong answer comes back in 1 day, a partly right answer in 3 days.
  // Right answers on distinct days move along STEPS.
  // With an exam date, no gap is longer than 1/7 of the days left.
  function nextDue(h) {
    if (!h.length) return today();
    const last = h[h.length - 1];
    let gap;
    if (last.score === 'wrong') gap = 1;
    else if (last.score === 'partly') gap = 3;
    else {
      const days = new Set();
      for (let i = h.length - 1; i >= 0 && h[i].score === 'right'; i--) days.add(h[i].date);
      gap = STEPS[Math.min(days.size - 1, STEPS.length - 1)];
    }
    if (EXAM) {
      const left = daysBetween(last.date, EXAM);
      if (left > 0) gap = Math.min(gap, Math.max(1, Math.round(left / 7)));
    }
    return addDays(last.date, gap);
  }

  function status(h) {
    if (!h.length) return { weak: false, confidentError: false, learned: false, due: true };
    const last = h[h.length - 1];
    const first = h[0].date;
    const laterRightDays = new Set(h.filter((e) => e.score === 'right' && e.date !== first).map((e) => e.date));
    return {
      weak: last.score !== 'right',
      confidentError: last.score === 'wrong' && last.confidence === 'sure',
      learned: last.score === 'right' && laterRightDays.size >= 3,
      due: nextDue(h) <= today(),
    };
  }

  const prompts = [...document.querySelectorAll('.prompt')];

  function renderBadge(p) {
    const h = history(p.id);
    const s = status(h);
    const badge = p.querySelector('.recall-badge');
    const parts = [];
    if (s.confidentError) parts.push('Confident error');
    else if (s.weak) parts.push('Weak');
    if (s.learned) parts.push('Learned');
    if (h.length) parts.push(s.due ? 'Due today' : 'Next: ' + nextDue(h));
    badge.textContent = parts.join(' · ');
    p.classList.toggle('is-weak', s.weak);
    p.classList.toggle('is-confident-error', s.confidentError);
    p.classList.toggle('is-due', s.due);
  }

  prompts.forEach((p) => {
    const details = p.querySelector('details');
    const summary = details.querySelector('summary');

    const badge = document.createElement('span');
    badge.className = 'recall-badge';
    p.querySelector('.cue').after(badge);

    const conf = document.createElement('div');
    conf.className = 'recall-confidence';
    conf.innerHTML =
      '<span>Before you open the answer, how sure are you?</span> ' +
      CONFIDENCE.map(
        (c) => `<label><input type="radio" name="c-${p.id}" value="${c}"> ${c}</label>`
      ).join(' ');
    details.before(conf);

    const hint = document.createElement('p');
    hint.className = 'recall-hint';
    hint.hidden = true;
    hint.textContent = 'Answer in your head or on paper, then choose how sure you are.';
    details.before(hint);

    summary.addEventListener('click', (e) => {
      if (!details.open && !conf.querySelector('input:checked')) {
        e.preventDefault();
        hint.hidden = false;
      }
    });

    const score = document.createElement('div');
    score.className = 'recall-score';
    score.innerHTML =
      '<span>Compare with your answer:</span> ' +
      SCORES.map((s) => `<button type="button" data-score="${s}">${s}</button>`).join(' ');
    details.append(score);
    score.addEventListener('click', (e) => {
      const btn = e.target.closest('button[data-score]');
      if (!btn) return;
      const picked = conf.querySelector('input:checked');
      (state.prompts[p.id] = history(p.id)).push({
        date: today(),
        confidence: picked ? picked.value : '',
        score: btn.dataset.score,
      });
      save();
      picked && (picked.checked = false);
      hint.hidden = true;
      details.open = false;
      renderBadge(p);
      renderLog();
    });

    renderBadge(p);
  });

  document.querySelectorAll('.cold-recall textarea').forEach((t, i) => {
    const id = t.closest('section').id || 'section-' + i;
    t.value = state.cold[id] || '';
    t.addEventListener('input', () => {
      state.cold[id] = t.value;
      save();
    });
  });

  function renderLog() {
    const tbody = document.querySelector('.recall-log tbody');
    if (!tbody) return;
    tbody.querySelectorAll('tr.recall-live').forEach((r) => r.remove());
    const byDate = {};
    prompts.forEach((p) =>
      history(p.id).forEach((e) => {
        const d = (byDate[e.date] ||= { right: 0, partly: 0, wrong: 0 });
        d[e.score] += 1;
      })
    );
    const dates = Object.keys(byDate).sort();
    const nextAll = prompts.map((p) => nextDue(history(p.id))).sort()[0] || today();
    dates.forEach((date, i) => {
      const d = byDate[date];
      const tr = document.createElement('tr');
      tr.className = 'recall-live';
      const next = i === dates.length - 1 ? nextAll : '';
      tr.innerHTML = `<td>${date}</td><td>All</td><td>${d.right} right, ${d.partly} partly, ${d.wrong} wrong</td><td>${next}</td>`;
      tbody.prepend(tr);
    });
    const due = prompts.filter((p) => status(history(p.id)).due).length;
    const summary = document.querySelector('.recall-due');
    if (summary) summary.textContent = `Due today: ${due} of ${prompts.length} prompts.`;
  }

  function setFilter(name) {
    document.body.dataset.filter = name;
    prompts.forEach((p) => {
      const s = status(history(p.id));
      const show = name === 'all' || (name === 'due' && s.due) || (name === 'weak' && s.weak);
      p.hidden = !show;
    });
    document.querySelectorAll('.recall-toolbar button[data-filter]').forEach((b) =>
      b.setAttribute('aria-pressed', String(b.dataset.filter === name))
    );
  }

  function exportResults() {
    const file = location.pathname.split('/').pop();
    const out = {
      outline: file,
      recallId: root.dataset.recallId || '',
      exported: today(),
      prompts: {},
    };
    prompts.forEach((p) => {
      const h = history(p.id);
      const s = status(h);
      out.prompts[p.id] = {
        cue: p.querySelector('.cue').textContent.trim(),
        kind: p.dataset.kind || '',
        weak: s.weak,
        confidentError: s.confidentError,
        history: h,
      };
    });
    const blob = new Blob([JSON.stringify(out, null, 2)], { type: 'application/json' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = file.replace(/\.html$/, '') + '.results.json';
    a.click();
    URL.revokeObjectURL(a.href);
  }

  const toolbar = document.querySelector('.recall-toolbar');
  if (toolbar) {
    toolbar.innerHTML =
      '<button type="button" data-filter="all">All prompts</button>' +
      '<button type="button" data-filter="due">Due today</button>' +
      '<button type="button" data-filter="weak">Weak spots</button>' +
      '<button type="button" data-action="export">Export results</button>' +
      '<span class="recall-due"></span>';
    toolbar.addEventListener('click', (e) => {
      const b = e.target.closest('button');
      if (!b) return;
      if (b.dataset.filter) setFilter(b.dataset.filter);
      if (b.dataset.action === 'export') exportResults();
    });
  }

  renderLog();
  setFilter('all');
})();
