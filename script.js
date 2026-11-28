document.addEventListener("DOMContentLoaded", () => {
    const buttons = document.querySelectorAll(".mode-btn");
    const form = document.getElementById("search-form");
    const input = document.getElementById("search-input");
    const submit = document.getElementById("search-submit");
    const statusEl = document.getElementById("status");
    const resultsEl = document.getElementById("results");

    let mode = "internet";

    const placeholders = {
        internet: "Search the internet...",
        ai: "Ask the AI anything...",
    };

    // Switch between Internet Search and AI Search
    buttons.forEach((btn) => {
        btn.addEventListener("click", () => {
            buttons.forEach((b) => b.classList.remove("active"));
            btn.classList.add("active");
            mode = btn.dataset.mode;
            input.placeholder = placeholders[mode];
            submit.style.background = mode === "ai" ? "#7b3fe4" : "#2f6fed";
            input.focus();
        });
    });

    form.addEventListener("submit", async (e) => {
        e.preventDefault();
        const term = input.value.trim();
        if (!term) return;

        setStatus("Searching...");
        resultsEl.innerHTML = "";
        submit.disabled = true;

        try {
            const response = await fetch("/search", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ term: term, mode: mode }),
            });

            const data = await response.json();
            if (!response.ok) {
                throw new Error(data.error || "Search failed");
            }

            renderResults(data.results);
            setStatus(`Saved search #${data.id} - ${data.results.length} result(s)`);
        } catch (err) {
            setStatus(err.message, true);
        } finally {
            submit.disabled = false;
        }
    });

    function setStatus(message, isError = false) {
        statusEl.textContent = message;
        statusEl.classList.toggle("error", isError);
    }

    function renderResults(results) {
        if (!results || results.length === 0) {
            resultsEl.innerHTML = '<div class="result"><p>No results found.</p></div>';
            return;
        }

        results.forEach((r) => {
            const card = document.createElement("div");
            card.className = "result";

            const title = document.createElement("h3");
            if (r.url) {
                const link = document.createElement("a");
                link.href = r.url;
                link.target = "_blank";
                link.rel = "noopener noreferrer";
                link.textContent = r.title || r.url;
                title.appendChild(link);
            } else {
                title.textContent = r.title || "Result";
            }

            const snippet = document.createElement("p");
            snippet.textContent = r.snippet || "";

            card.appendChild(title);
            card.appendChild(snippet);
            resultsEl.appendChild(card);
        });
    }
});
