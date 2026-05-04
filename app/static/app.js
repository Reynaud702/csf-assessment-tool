// CSF 2.0 Assessment Tool — frontend logic

const form = document.getElementById('assessment-form');
const scoreBtn = document.getElementById('score-btn');
const exportBtn = document.getElementById('export-btn');
const progressEl = document.getElementById('progress');
const resultsEl = document.getElementById('results');
const orgInput = document.getElementById('org-name');

const total = parseInt(progressEl.textContent.split('/')[1].trim(), 10);

function collectAnswers() {
    const data = new FormData(form);
    const answers = {};
    for (const [k, v] of data.entries()) {
        answers[k] = parseInt(v, 10);
    }
    return answers;
}

function updateProgress() {
    const count = Object.keys(collectAnswers()).length;
    progressEl.textContent = `${count} / ${total} answered`;
}

form.addEventListener('change', updateProgress);

function tierColor(pct) {
    if (pct < 25) return 'low';
    if (pct < 50) return 'low';
    if (pct < 80) return 'med';
    return 'high';
}

function renderResults(result) {
    document.getElementById('overall-pct').textContent = `${Math.round(result.overall_pct)}%`;
    document.getElementById('overall-tier').textContent = result.overall_tier;

    const circle = document.getElementById('overall-circle');
    const pct = result.overall_pct;
    const colorVar = pct < 50 ? '--danger' : pct < 80 ? '--warn' : '--success';
    const fill = getComputedStyle(document.documentElement).getPropertyValue(colorVar).trim();
    circle.style.background = `conic-gradient(${fill} ${pct}%, var(--bg-input) ${pct}%)`;

    // Per-function bars
    const bars = document.getElementById('function-bars');
    bars.innerHTML = '';
    for (const [code, info] of Object.entries(result.functions)) {
        const cls = tierColor(info.pct);
        const div = document.createElement('div');
        div.className = 'fn-bar';
        div.innerHTML = `
            <div class="fn-bar-header">
                <span><strong>${code}</strong> ${info.name} <span class="muted">— ${info.tier}</span></span>
                <span>${info.pct}%</span>
            </div>
            <div class="fn-bar-track">
                <div class="fn-bar-fill ${cls}" style="width: 0%"></div>
            </div>
        `;
        bars.appendChild(div);
        // animate
        requestAnimationFrame(() => {
            div.querySelector('.fn-bar-fill').style.width = `${info.pct}%`;
        });
    }

    // Recommendations
    const recs = document.getElementById('recommendations');
    recs.innerHTML = '';
    if (result.recommendations.length === 0) {
        recs.innerHTML = '<li>No critical gaps identified. Keep up regular reviews.</li>';
    } else {
        for (const r of result.recommendations) {
            const li = document.createElement('li');
            const priClass = r.priority_score >= 6 ? 'high-pri'
                           : r.priority_score >= 3 ? 'med-pri' : '';
            li.className = priClass;
            li.innerHTML = `
                <strong>${r.function} — ${r.category}</strong>: ${escapeHtml(r.question)}
                <div style="margin-top: 0.3rem;">${escapeHtml(r.recommendation)}</div>
                <div class="rec-meta">Priority score: ${r.priority_score} (weight ${r.weight}, current answer ${r.answer}/3)</div>
            `;
            recs.appendChild(li);
        }
    }

    resultsEl.classList.remove('hidden');
    resultsEl.scrollIntoView({ behavior: 'smooth' });
    exportBtn.disabled = false;
}

function escapeHtml(s) {
    return String(s)
        .replaceAll('&', '&amp;')
        .replaceAll('<', '&lt;')
        .replaceAll('>', '&gt;')
        .replaceAll('"', '&quot;');
}

scoreBtn.addEventListener('click', async () => {
    const answers = collectAnswers();
    if (Object.keys(answers).length === 0) {
        alert('Please answer at least one question first.');
        return;
    }
    scoreBtn.disabled = true;
    scoreBtn.textContent = 'Scoring…';
    try {
        const res = await fetch('/api/score', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ answers }),
        });
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        const result = await res.json();
        renderResults(result);
    } catch (err) {
        alert('Scoring failed: ' + err.message);
    } finally {
        scoreBtn.disabled = false;
        scoreBtn.textContent = 'Score Assessment';
    }
});

exportBtn.addEventListener('click', async () => {
    const answers = collectAnswers();
    const orgName = orgInput.value.trim() || 'Organization';
    try {
        const res = await fetch('/api/export', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ answers, org_name: orgName }),
        });
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        const blob = await res.blob();
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `csf-assessment-${orgName.replaceAll(' ', '_')}.json`;
        document.body.appendChild(a);
        a.click();
        a.remove();
        URL.revokeObjectURL(url);
    } catch (err) {
        alert('Export failed: ' + err.message);
    }
});

updateProgress();
