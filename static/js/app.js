/**
 * AI Practical Laboratory - Core Client-Side Utilities
 * Progress tracking, search filters, code copy, UI/Non-UI mode toggle
 */

document.addEventListener("DOMContentLoaded", () => {
    initProgressTracking();
    initDashboardSearch();
    initCodeCopy();
    initUiModeToggle();
});

function initProgressTracking() {
    const STATUS_CYCLE = ["not-started", "in-progress", "completed"];

    const pills = document.querySelectorAll(".progress-pill");
    pills.forEach(pill => {
        const practicalId = pill.dataset.practicalId;
        if (!practicalId) return;

        const savedStatus = localStorage.getItem(`ai_lab_status_${practicalId}`) || "not-started";
        updatePillUI(pill, savedStatus);

        pill.addEventListener("click", (e) => {
            e.stopPropagation();
            const currentStatus = pill.dataset.currentStatus || "not-started";
            const nextIdx = (STATUS_CYCLE.indexOf(currentStatus) + 1) % STATUS_CYCLE.length;
            const nextStatus = STATUS_CYCLE[nextIdx];
            localStorage.setItem(`ai_lab_status_${practicalId}`, nextStatus);
            updatePillUI(pill, nextStatus);
            updateProgressSummary();
        });
    });

    updateProgressSummary();
}

function updatePillUI(pill, status) {
    pill.dataset.currentStatus = status;
    pill.className = `progress-pill status-${status}`;
    const labels = {
        "not-started": "○ Not Started",
        "in-progress": "◐ In Progress",
        "completed": "● Completed"
    };
    pill.textContent = labels[status] || "Not Started";
}

function updateProgressSummary() {
    let completed = 0;
    let inProgress = 0;
    for (let i = 1; i <= 12; i++) {
        const st = localStorage.getItem(`ai_lab_status_${i}`);
        if (st === "completed") completed++;
        else if (st === "in-progress") inProgress++;
    }

    const completedEl = document.getElementById("statsCompletedCount");
    const progressEl = document.getElementById("statsInProgressCount");
    const progressBar = document.getElementById("overallProgressBar");

    if (completedEl) completedEl.textContent = completed;
    if (progressEl) progressEl.textContent = inProgress;
    if (progressBar) {
        const pct = Math.round((completed / 12) * 100);
        progressBar.style.width = `${pct}%`;
        progressBar.textContent = pct ? `${pct}%` : "";
    }
}

function initDashboardSearch() {
    const searchInput = document.getElementById("practicalSearchInput");
    const categoryPills = document.querySelectorAll(".category-filter-btn");
    const cards = document.querySelectorAll(".practical-card-col");

    if (!searchInput && !categoryPills.length) return;

    let activeCategory = "all";
    let activeQuery = "";

    function filterCards() {
        cards.forEach(card => {
            const title = (card.dataset.title || "").toLowerCase();
            const category = (card.dataset.category || "").toLowerCase();
            const tags = (card.dataset.tags || "").toLowerCase();
            const textContent = (card.textContent || "").toLowerCase();

            const matchesCategory = (activeCategory === "all") || (category === activeCategory.toLowerCase());
            const matchesQuery = !activeQuery ||
                title.includes(activeQuery) ||
                tags.includes(activeQuery) ||
                textContent.includes(activeQuery);

            card.style.display = (matchesCategory && matchesQuery) ? "" : "none";
        });
    }

    if (searchInput) {
        searchInput.addEventListener("input", (e) => {
            activeQuery = e.target.value.trim().toLowerCase();
            filterCards();
        });
    }

    categoryPills.forEach(btn => {
        btn.addEventListener("click", () => {
            categoryPills.forEach(b => {
                b.classList.remove("active", "btn-primary");
                b.classList.add("btn-outline-secondary");
            });
            btn.classList.add("active", "btn-primary");
            btn.classList.remove("btn-outline-secondary");
            activeCategory = btn.dataset.category || "all";
            filterCards();
        });
    });
}

function initCodeCopy() {
    const copyBtns = document.querySelectorAll(".btn-copy-code");
    copyBtns.forEach(btn => {
        btn.addEventListener("click", () => {
            const targetId = btn.dataset.targetCode;
            const codeEl = document.getElementById(targetId);
            if (!codeEl) return;

            navigator.clipboard.writeText(codeEl.textContent).then(() => {
                const originalHtml = btn.innerHTML;
                btn.innerHTML = `<i class="fas fa-check text-success"></i> Copied!`;
                setTimeout(() => { btn.innerHTML = originalHtml; }, 2000);
            }).catch(err => console.error("Failed to copy text: ", err));
        });
    });
}

/** UI Mode ON = interactive UI + animated output; OFF = Non-UI code + console output */
window.initUiModeToggle = function initUiModeToggle() {
    const toggle = document.getElementById("uiModeToggle");
    const uiPanel = document.getElementById("uiModePanel");
    const nonUiPanel = document.getElementById("nonUiModePanel");
    if (!toggle || !uiPanel || !nonUiPanel) return;

    const titleEl = document.getElementById("modeTitle");
    const hintEl = document.getElementById("modeHint");
    const labelUi = document.getElementById("labelUi");
    const labelNonUi = document.getElementById("labelNonUi");

    function applyMode(uiOn) {
        uiPanel.hidden = !uiOn;
        nonUiPanel.hidden = uiOn;
        if (titleEl) titleEl.textContent = uiOn ? "UI Mode ON" : "UI Mode OFF";
        if (hintEl) {
            hintEl.textContent = uiOn
                ? "Interactive program + animated real-life UI output"
                : "Standalone Non-UI Python program + console output";
        }
        if (labelUi) labelUi.classList.toggle("active", uiOn);
        if (labelNonUi) labelNonUi.classList.toggle("active", !uiOn);
        localStorage.setItem("ai_lab_ui_mode", uiOn ? "on" : "off");
    }

    const saved = localStorage.getItem("ai_lab_ui_mode");
    if (saved === "off") toggle.checked = false;
    applyMode(toggle.checked);

    toggle.addEventListener("change", () => applyMode(toggle.checked));
};

window.runConsoleProgram = async function runConsoleProgram(practicalId) {
    const out = document.getElementById("consoleOutput");
    const status = document.getElementById("consoleStatus");
    const btn = document.getElementById("btnRunConsole");
    if (!out) return;

    if (btn) btn.disabled = true;
    if (status) status.innerHTML = `<span class="loading-dots">Running</span>`;
    out.textContent = "Executing standalone Non-UI program...\n";

    try {
        const res = await fetch(`/api/practical/${practicalId}/console`, { method: "POST" });
        const data = await res.json();
        let text = "";
        if (data.stdout) text += data.stdout;
        if (data.stderr) text += (text ? "\n" : "") + "[stderr]\n" + data.stderr;
        if (data.error && !text) text = "Error: " + data.error;
        out.textContent = text || "(No output produced)";
        if (status) {
            status.textContent = data.returncode === 0 ? "Finished ✓" : `Exit ${data.returncode}`;
            status.style.color = data.returncode === 0 ? "#5eead4" : "#fca5a5";
        }
    } catch (err) {
        out.textContent = "Failed to run console program: " + err.message;
        if (status) {
            status.textContent = "Error";
            status.style.color = "#fca5a5";
        }
    } finally {
        if (btn) btn.disabled = false;
    }
};
