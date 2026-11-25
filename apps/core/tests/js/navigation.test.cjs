const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { resolve } = require('node:path');
const { test } = require('node:test');
const { runInNewContext } = require('node:vm');

const script = readFileSync(resolve(__dirname, '../../static/core/navigation.js'), 'utf8');
const current = 'http://testserver/event/mutirao/details/';
const origin = '/event/list/?q=Mutirao&open=true&page=3';

function setup(options = {}) {
    let href = options.href ?? origin;
    const link = {
        target: options.target ?? '',
        get href() { return new URL(href, current).href; },
        set href(value) { href = value; },
    };
    const listeners = {};
    const cache = options.cache ?? new Map();
    let backCalls = 0;
    const history = {
        state: options.state ?? null,
        length: options.length ?? 2,
        replaceState(value) {
            if (options.blockHistory) throw Error('blocked');
            this.state = value;
        },
        back() { backCalls++; },
    };
    const context = {
        URL,
        window: {
            location: { href: current }, history,
            sessionStorage: {
                getItem(key) { if (options.blockStorage) throw Error('blocked'); return cache.get(key); },
                setItem(key, value) { if (options.blockStorage) throw Error('blocked'); cache.set(key, value); },
            },
        },
        document: {
            referrer: options.referrer ?? 'http://testserver' + origin,
            querySelectorAll: () => options.noLinks ? [] : [link],
            addEventListener: (name, handler) => { listeners[name] = handler; },
        },
    };
    runInNewContext(script, context);
    return {
        link, history, cache,
        get backCalls() { return backCalls; },
        click(overrides = {}) {
            const event = {
                target: { closest: () => link }, button: 0, defaultPrevented: false,
                preventDefault() { this.defaultPrevented = true; }, ...overrides,
            };
            listeners.click?.(event);
            return event;
        },
    };
}

test('retorna pelo histórico preservando a página e os filtros', () => {
    const page = setup();
    assert.equal(page.link.href, 'http://testserver' + origin);
    assert.equal(page.click().defaultPrevented, true);
    assert.equal(page.backCalls, 1);
});

test('nova aba sem histórico usa o href da origem', () => {
    const page = setup({ length: 1 });
    assert.equal(page.click().defaultPrevented, false);
    assert.equal(page.backCalls, 0);
    assert.equal(page.link.href, 'http://testserver' + origin);
});

test('acesso direto ou referência externa mantém o destino padrão', () => {
    for (const referrer of ['', 'https://externo.example/', 'invalido']) {
        const page = setup({ referrer, href: '/' });
        assert.equal(page.link.href, 'http://testserver/');
        assert.equal(page.click().defaultPrevented, false);
    }
});

test('preserva a origem ao retornar aos mesmos detalhes depois de um POST', () => {
    const initial = setup();
    const afterPost = setup({ cache: initial.cache, referrer: current, href: '/' });
    assert.equal(afterPost.link.href, 'http://testserver' + origin);
    assert.equal(afterPost.click().defaultPrevented, false);
});

test('restaura a origem do registro de histórico ao voltar de outra tela', () => {
    const initial = setup();
    const restored = setup({ state: initial.history.state, referrer: 'http://testserver/volunteer/qrcode/', href: '/' });
    assert.equal(restored.link.href, 'http://testserver' + origin);
});

test('ignora destinos externos ou para os mesmos detalhes no armazenamento', () => {
    for (const backUrl of ['https://externo.example/', current, 'javascript:alert(1)']) {
        const state = { voluntreeNavigation: { path: '/event/mutirao/details/', backUrl } };
        const page = setup({ state, referrer: '', href: '/' });
        assert.equal(page.link.href, 'http://testserver/');
    }
});

test('funciona com armazenamento e alterações do histórico bloqueados', () => {
    const page = setup({ blockStorage: true, blockHistory: true });
    assert.equal(page.click().defaultPrevented, true);
    assert.equal(page.backCalls, 1);
});

test('respeita cliques modificados, botão direito e destinos em outra aba', () => {
    for (const options of [{ ctrlKey: true }, { metaKey: true }, { shiftKey: true }, { altKey: true }, { button: 1 }]) {
        const page = setup();
        assert.equal(page.click(options).defaultPrevented, false);
        assert.equal(page.backCalls, 0);
    }
    const page = setup({ target: '_blank' });
    assert.equal(page.click().defaultPrevented, false);
});

test('não interfere em links comuns ou eventos já tratados', () => {
    const page = setup();
    page.click({ target: { closest: () => null } });
    page.click({ defaultPrevented: true });
    assert.equal(page.backCalls, 0);
});

test('páginas sem link de voltar não alteram o histórico', () => {
    const page = setup({ noLinks: true });
    assert.equal(page.history.state, null);
});
