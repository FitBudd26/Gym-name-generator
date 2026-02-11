const form = document.getElementById('generator-form');
const generateBtn = document.getElementById('generate-btn');
const btnText = generateBtn.querySelector('.btn-text');
const btnLoader = generateBtn.querySelector('.btn-loader');
const resultsDiv = document.getElementById('results');
const resultsContent = document.getElementById('results-content');
const errorDiv = document.getElementById('error');
const regenerateBtn = document.getElementById('regenerate-btn');

regenerateBtn.addEventListener('click', () => {
  form.dispatchEvent(new Event('submit'));
});

form.addEventListener('submit', async (e) => {
  e.preventDefault();

  const gymType = document.getElementById('gymType').value;
  const gymSize = document.getElementById('gymSize').value;
  const location = document.getElementById('location').value.trim();
  const style = document.getElementById('style').value;

  setLoading(true);
  hideError();
  resultsDiv.hidden = true;

  try {
    const res = await fetch('/api/generate', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        gymType,
        brandStyles: [style],
        targetAudience: 'General Adults',
        location,
        businessVision: gymSize,
      }),
    });

    const data = await res.json();

    if (!res.ok) {
      throw new Error(data.error || 'Something went wrong.');
    }

    displayResults(data.result);
  } catch (err) {
    showError(err.message);
  } finally {
    setLoading(false);
  }
});

function displayResults(text) {
  resultsContent.innerHTML = formatResponse(text);
  resultsDiv.hidden = false;
  resultsDiv.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

function formatResponse(text) {
  const lines = text.split('\n');
  let html = '';
  let inNames = false;

  for (const line of lines) {
    const trimmed = line.trim();

    if (trimmed.includes('Gym Name Ideas')) {
      html += '<div class="section-title">Gym Name Ideas</div>';
      inNames = true;
      continue;
    }

    if (trimmed.includes('Branding Insight')) {
      inNames = false;
      html += '<div class="section-title">Branding Insight</div>';
      continue;
    }

    if (trimmed.includes('Handle Tip')) {
      inNames = false;
      html += '<div class="section-title">Handle Tip</div>';
      continue;
    }

    if (inNames && /^\d+[\.\)]/.test(trimmed)) {
      const match = trimmed.match(/^(\d+[\.\)])\s*(.+)/);
      if (match) {
        html += '<div class="name-item"><span class="name-number">' + match[1] + '</span>' + match[2] + '</div>';
        continue;
      }
    }

    if (trimmed) {
      html += '<div class="section-body">' + trimmed + '</div>';
    }
  }

  return html;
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
