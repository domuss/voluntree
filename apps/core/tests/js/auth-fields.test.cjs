const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { resolve } = require('node:path');
const { test } = require('node:test');
const { runInNewContext } = require('node:vm');

const template = readFileSync(resolve(__dirname, '../../templates/base_auth.html'), 'utf8');
const scripts = [...template.matchAll(/<script>([\s\S]*?)<\/script>/g)];
const script = scripts.at(-1)[1];

function setup({ value = '', required = true, disabled = false } = {}) {
    const listeners = {};
    const attributes = {};
    const classes = new Set();
    let focused = false;
    const control = {
        value, disabled,
        get validity() { return { valueMissing: required && this.value === '', typeMismatch: false }; },
        setAttribute(name, val) { attributes[name] = val; },
        addEventListener(name, fn) { listeners[name] = fn; },
        focus() { focused = true; },
    };
    const message = { textContent: '', dataset: { help: '' } };
    const field = {
        dataset: {},
        classList: {
            contains(name) { return classes.has(name); },
            toggle(name, state) { if (state) classes.add(name); else classes.delete(name); },
        },
        querySelector(selector) {
            if (selector.split(',').some((part) => part.trim() === 'select')) return control;
            if (selector === '.field-support') return { id: 'id_profile_type_support' };
            if (selector === '[data-field-message]') return message;
            return null;
        },
    };
    const form = {
        querySelectorAll(selector) { return selector === '[data-field]' ? [field] : []; },
        addEventListener(name, fn) { listeners['form-' + name] = fn; },
    };
    runInNewContext(script, {
        document: {
            querySelectorAll(selector) {
                if (selector === '[data-field]') return [field];
                if (selector === 'form[data-validate]') return [form];
                return [];
            },
        },
    });
    return {
        control, attributes, classes, message,
        get focused() { return focused; },
        submit() {
            const event = { defaultPrevented: false, preventDefault() { this.defaultPrevented = true; } };
            listeners['form-submit'](event);
            return event;
        },
        input(value) { control.value = value; listeners.input(); },
    };
}

test('tipo de perfil vazio impede envio e mostra erro acessível sem falhar com select', () => {
    const page = setup();
    assert.equal(page.submit().defaultPrevented, true);
    assert.equal(page.focused, true);
    assert.equal(page.attributes['aria-invalid'], 'true');
    assert.equal(page.message.textContent, 'Preencha este campo.');
    page.input('organization');
    assert.equal(page.attributes['aria-invalid'], 'false');
    assert.equal(page.submit().defaultPrevented, false);
});

test('perfil selecionado permite enviar o cadastro e configura a descrição do campo', () => {
    const page = setup({ value: 'volunteer' });
    assert.equal(page.submit().defaultPrevented, false);
    assert.equal(page.attributes['aria-describedby'], 'id_profile_type_support');
    assert.equal(page.classes.has('is-filled'), true);
});

test('campo desabilitado não bloqueia o envio nem recebe erro de obrigatório', () => {
    const page = setup({ disabled: true });
    assert.equal(page.submit().defaultPrevented, false);
    assert.equal(page.attributes['aria-invalid'], 'false');
});
