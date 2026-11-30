// Só apresenta sucesso depois da resposta do servidor; mantém os dados em falhas.
(() => {
    let pending = false;
    document.addEventListener("submit", async (event) => {
        const form = event.target.closest("form[data-safe-form]");
        if (!form) return;
        event.preventDefault();
        if (pending) return;
        pending = true;
        const buttons = [...form.querySelectorAll("button")];
        const status = form.querySelector("[data-request-status]");
        buttons.forEach(button => { button.disabled = true; });
        form.setAttribute("aria-busy", "true");
        if (status) status.textContent = "Salvando…";
        try {
            const response = await fetch(form.action || location.href, {
                method: "POST", body: new FormData(form), credentials: "same-origin",
                headers: {"X-Requested-With": "XMLHttpRequest"},
            });
            if (!response.ok) throw new Error("request failed");
            if (response.headers.get("Content-Type")?.includes("application/json")) {
                const result = await response.json();
                if (!result.redirect_url) throw new Error("invalid response");
                location.assign(result.redirect_url);
                return;
            }
            if (response.redirected) {
                location.assign(response.url);
                return;
            }
            const page = new DOMParser().parseFromString(await response.text(), "text/html");
            const updated = page.querySelector("form[data-safe-form]");
            if (!updated) throw new Error("invalid response");
            form.replaceWith(updated);
            updated.querySelector('[aria-invalid="true"]')?.focus();
        } catch {
            if (status) status.textContent = "A operação não foi confirmada. Confira sua conexão e tente novamente.";
        } finally {
            buttons.forEach(button => { button.disabled = false; });
            form.removeAttribute("aria-busy");
            pending = false;
        }
    });

    async function loadList(url) {
        const panel = document.querySelector("[data-list-panel]");
        if (!panel || pending) return;
        pending = true;
        const status = panel.querySelector("[data-list-status]");
        panel.setAttribute("aria-busy", "true");
        status.textContent = "Carregando…";
        try {
            const response = await fetch(url, {credentials: "same-origin"});
            if (!response.ok) throw new Error("request failed");
            if (response.redirected) { location.assign(response.url); return; }
            const page = new DOMParser().parseFromString(await response.text(), "text/html");
            const updated = page.querySelector("[data-list-panel]");
            if (!updated) throw new Error("invalid response");
            panel.replaceWith(updated);
            history.replaceState(null, "", response.url);
            updated.querySelector("[data-list-status]").textContent = "Lista atualizada.";
        } catch {
            status.textContent = "Não foi possível carregar. A lista anterior foi mantida. Tente novamente.";
        } finally {
            panel.removeAttribute("aria-busy");
            pending = false;
        }
    }

    document.addEventListener("submit", event => {
        const form = event.target.closest("form[data-list-form]");
        if (!form) return;
        event.preventDefault();
        const url = new URL(location.href);
        url.search = new URLSearchParams(new FormData(form)).toString();
        loadList(url);
    });
    document.addEventListener("click", event => {
        const link = event.target.closest('[data-list-panel] [data-list-link], [data-list-panel] nav[aria-label="Paginação"] a');
        if (!link || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey || event.button !== 0) return;
        event.preventDefault();
        loadList(link.href);
    });
})();
