const form = document.getElementById('generator-form');
const generateBtn = document.getElementById('generate-btn');
const btnText = generateBtn.querySelector('.btn-text');
const btnLoader = generateBtn.querySelector('.btn-loader');
const emailGate = document.getElementById('email-gate');
const gateEmail = document.getElementById('gate-email');
const gateSubmit = document.getElementById('gate-submit');
const resultsDiv = document.getElementById('results');
const namesList = document.getElementById('names-list');
const brandingInsight = document.getElementById('branding-insight');
const regenerateBtn = document.getElementById('regenerate-btn');
const errorDiv = document.getElementById('error');

let pendingResult = null;
let capturedEmail = '';
const selectedVibes = new Set();
const MAX_VIBES = 2;

// Chip selection logic
document.querySelectorAll('#vibe-chips .chip').forEach(chip => {
  chip.addEventListener('click', () => {
    const value = chip.dataset.value;

    if (chip.classList.contains('selected')) {
      chip.classList.remove('selected');
      selectedVibes.delete(value);
    } else if (selectedVibes.size < MAX_VIBES) {
      chip.classList.add('selected');
      selectedVibes.add(value);
    }

    // Disable unselected chips when max reached
    document.querySelectorAll('#vibe-chips .chip').forEach(c => {
      if (!c.classList.contains('selected')) {
        c.classList.toggle('disabled', selectedVibes.size >= MAX_VIBES);
      }
    });
  });
});

// Form submit -> generate names -> show email gate
form.addEventListener('submit', async (e) => {
  e.preventDefault();
  hideError();

  const gymType = document.getElementById('gymType').value;
  const location = document.getElementById('location').value.trim();

  if (!gymType) {
    showError('Please select a gym type.');
    return;
  }
  if (selectedVibes.size === 0) {
    showError('Please select at least one brand vibe.');
    return;
  }

  setLoading(true);
  resultsDiv.hidden = true;
  emailGate.hidden = true;

  try {
    const res = await fetch('/api/generate', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        gymType,
        brandVibes: Array.from(selectedVibes),
        location,
        email: capturedEmail,
      }),
    });

    const data = await res.json();
    if (!res.ok) throw new Error(data.error || 'Something went wrong.');

    pendingResult = data.result;

    if (capturedEmail) {
      showResults(pendingResult);
    } else {
      form.hidden = true;
      emailGate.hidden = false;
    }
  } catch (err) {
    showError(err.message);
  } finally {
    setLoading(false);
  }
});

// Email gate submit
gateSubmit.addEventListener('click', () => {
  const email = gateEmail.value.trim();
  if (!email || !email.includes('@')) {
    gateEmail.style.borderColor = '#dc2626';
    return;
  }
  capturedEmail = email;
  emailGate.hidden = true;

  // Save email to server
  fetch('/api/save-email', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ email: capturedEmail }),
  }).catch(() => {});

  showResults(pendingResult);
});

gateEmail.addEventListener('keydown', (e) => {
  if (e.key === 'Enter') {
    e.preventDefault();
    gateSubmit.click();
  }
});

// Regenerate
regenerateBtn.addEventListener('click', () => {
  resultsDiv.hidden = true;
  form.hidden = false;
  form.dispatchEvent(new Event('submit'));
});

function showResults(text) {
  const { names, insight } = parseResult(text);

  namesList.innerHTML = '';
  names.forEach(name => {
    const li = document.createElement('li');
    li.innerHTML =
      '<span class="name-text">' + escapeHtml(name) + '</span>' +
      '<span class="name-actions">' +
        '<button class="copy-btn" title="Copy">' +
          '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 01-2-2V4a2 2 0 012-2h9a2 2 0 012 2v1"/></svg>' +
        '</button>' +
        '<button class="save-btn" title="Save">' +
          '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20.84 4.61a5.5 5.5 0 00-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 00-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 000-7.78z"/></svg>' +
        '</button>' +
      '</span>';

    // Copy handler
    li.querySelector('.copy-btn').addEventListener('click', function() {
      navigator.clipboard.writeText(name);
      const actions = this.parentElement;
      const toast = document.createElement('span');
      toast.className = 'copied-toast';
      toast.textContent = 'Copied!';
      actions.appendChild(toast);
      setTimeout(() => toast.remove(), 1200);
    });

    // Save/heart handler
    li.querySelector('.save-btn').addEventListener('click', function() {
      this.classList.toggle('saved');
    });

    namesList.appendChild(li);
  });

  brandingInsight.innerHTML = insight
    ? '<strong>Branding Direction:</strong> ' + escapeHtml(insight)
    : '';

  form.hidden = true;
  resultsDiv.hidden = false;
}

function parseResult(text) {
  const lines = text.split('\n');
  const names = [];
  let insight = '';
  let inNames = false;
  let inInsight = false;

  for (const line of lines) {
    const trimmed = line.trim();

    if (trimmed.includes('Gym Name Ideas')) { inNames = true; inInsight = false; continue; }
    if (trimmed.includes('Branding Insight') || trimmed.includes('Branding Direction')) { inNames = false; inInsight = true; continue; }
    if (trimmed.includes('Handle Tip')) { inInsight = false; continue; }

    if (inNames && /^\d+[\.\)]/.test(trimmed)) {
      const match = trimmed.match(/^\d+[\.\)]\s*(.+)/);
      if (match) names.push(match[1]);
    }

    if (inInsight && trimmed) {
      insight += (insight ? ' ' : '') + trimmed;
    }
  }

  return { names, insight };
}

function escapeHtml(str) {
  const div = document.createElement('div');
  div.textContent = str;
  return div.innerHTML;
}

function setLoading(loading) {
  generateBtn.disabled = loading;
  btnText.hidden = loading;
  btnLoader.hidden = !loading;
}

function showError(msg) {
  errorDiv.textContent = msg;
  errorDiv.hidden = false;
}

function hideError() {
  errorDiv.hidden = true;
}
