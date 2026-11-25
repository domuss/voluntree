(() => {
    const links = document.querySelectorAll('a[data-back-link]');
    if (!links.length) return;

    const current = new URL(window.location.href);
    const safeTarget = (value) => {
        if (!value) return null;
        try {
            const target = new URL(value, current);
            return target.origin === current.origin && !target.username && !target.password
                && target.pathname !== current.pathname ? target : null;
        } catch {
            return null;
        }
    };
    let referrer = null;
    try {
        if (document.referrer) referrer = new URL(document.referrer);
    } catch { /* A ausência de uma origem válida mantém o link padrão. */ }

    const storageKey = `voluntree.back:${current.pathname}`;
    const state = window.history.state;
    const saved = state?.voluntreeNavigation;
    let target = saved?.path === current.pathname ? safeTarget(saved.backUrl) : null;
    // POSTs que retornam aos mesmos detalhes não devem perder a origem inicial.
    if (!target && referrer?.origin === current.origin && referrer.pathname === current.pathname) {
        try { target = safeTarget(window.sessionStorage.getItem(storageKey)); } catch { /* Opcional. */ }
    }
    target ||= safeTarget(links[0].href);
    if (!target) return;

    const backUrl = target.pathname + target.search + target.hash;
    links.forEach(link => { link.href = backUrl; });
    try {
        window.history.replaceState({
            ...state, voluntreeNavigation: { path: current.pathname, backUrl },
        }, '', current.href);
    } catch { /* O href continua funcionando quando o histórico não está disponível. */ }
    try { window.sessionStorage.setItem(storageKey, backUrl); } catch { /* Opcional. */ }

    document.addEventListener('click', event => {
        const link = event.target.closest?.('a[data-back-link]');
        if (!link || event.defaultPrevented || event.button !== 0
            || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey
            || (link.target && link.target !== '_self')) return;
        const destination = safeTarget(link.href);
        if (destination && referrer?.href === destination.href && window.history.length > 1) {
            event.preventDefault();
            window.history.back();
        }
    });
})();
