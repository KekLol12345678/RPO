const resultArea = document.getElementById("result-area");
const clearBtn = document.getElementById("clear-btn");

function showLoading() {
    resultArea.innerHTML = '<p class="loading">Загрузка...</p>';
}

function showError(msg) {
    resultArea.innerHTML = '<div class="error">Ошибка: ' + msg + '</div>';
}

function showStat(metric, value) {
    resultArea.innerHTML = `
        <div class="stat-card">
            <div class="label">${metric}</div>
            <div class="value">${value}</div>
        </div>
    `;
}

function showChart(url) {
    resultArea.innerHTML = `
        <div class="chart-container">
            <img src="${url}" alt="График">
        </div>
    `;
}

document.querySelectorAll(".action-btn[data-action]").forEach(btn => {
    btn.addEventListener("click", async () => {
        const action = btn.dataset.action;
        showLoading();

        try {
            if (action === "value") {
                const endpoint = btn.dataset.endpoint;
                const resp = await fetch("/api/value/" + endpoint);
                if (!resp.ok) throw new Error(resp.status);
                const data = await resp.json();
                showStat(data.metric, data.value);
            }

            if (action === "chart") {
                const kind = btn.dataset.kind;
                showChart("/api/chart/" + kind + "?t=" + Date.now());
            }
        } catch (e) {
            showError(e.message);
        }
    });
});

clearBtn.addEventListener("click", () => {
    resultArea.innerHTML = '<p class="placeholder">Нажмите кнопку слева</p>';
});
