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
})();
