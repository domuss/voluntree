const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { resolve } = require('node:path');
const { test } = require('node:test');
const { runInNewContext } = require('node:vm');

const script = readFileSync(resolve(__dirname, '../../../user/static/user/signup-profile.js'), 'utf8');

function setup(value = '') {
    const listeners = {};
    const profile = { value, addEventListener(name, fn) { listeners[name] = fn; } };
    function documentField(kind) {
        const attributes = {};
        const classes = new Set(['is-invalid']);
        const input = {
            value: kind === 'volunteer' ? '93541134780' : '',
            disabled: false, required: false,
            setAttribute(name, value) { attributes[name] = value; },
        };
        return {
            dataset: { profileDocument: kind }, input, attributes, classes, hidden: false,
            classList: { remove(name) { classes.delete(name); } },
            toggleAttribute(name, active) { if (active) attributes[name] = ''; else delete attributes[name]; },
            querySelector() { return input; },
        };
    }
    const cpf = documentField('volunteer');
    const cnpj = documentField('organization');
    const form = {
        querySelector() { return profile; },
        querySelectorAll() { return [cpf, cnpj]; },
    };
    runInNewContext(script, { document: { querySelectorAll() { return [form]; } } });
    return {
        cpf, cnpj,
        select(value) { profile.value = value; listeners.change(); },
        submittedDocuments() {
            return [cpf, cnpj].filter((field) => !field.input.disabled).map((field) => field.dataset.profileDocument);
        },
    };
}

test('sem tipo selecionado mantém CPF e CNPJ ocultos e fora do envio', () => {
    const page = setup();
    assert.equal(page.cpf.hidden, true);
    assert.equal(page.cnpj.hidden, true);
    assert.equal(page.cpf.input.required, false);
    assert.equal(page.cnpj.input.required, false);
    assert.deepEqual(page.submittedDocuments(), []);
});

test('voluntário inicial ou preservado após erro mostra somente CPF obrigatório', () => {
    const page = setup('volunteer');
    assert.equal(page.cpf.hidden, false);
    assert.equal(page.cpf.input.required, true);
    assert.equal(page.cnpj.hidden, true);
    assert.equal(page.cnpj.input.disabled, true);
    assert.deepEqual(page.submittedDocuments(), ['volunteer']);
});

test('organização inicial mostra somente CNPJ obrigatório', () => {
    const page = setup('organization');
    assert.equal(page.cnpj.hidden, false);
    assert.equal(page.cnpj.input.required, true);
    assert.equal(page.cpf.hidden, true);
    assert.equal(page.cpf.input.disabled, true);
});

test('trocar de perfil não envia o documento anterior e permite recuperar o valor ao voltar', () => {
    const page = setup('volunteer');
    page.select('organization');
    assert.equal(page.cpf.hidden, true);
    assert.equal(page.cpf.input.disabled, true);
    assert.equal(page.cpf.input.required, false);
    assert.equal(page.cpf.classes.has('is-invalid'), false);
    assert.equal(page.cpf.attributes['aria-invalid'], 'false');
    assert.equal(page.cnpj.hidden, false);
    assert.equal(page.cnpj.input.required, true);
    assert.deepEqual(page.submittedDocuments(), ['organization']);
    page.select('volunteer');
    assert.equal(page.cpf.input.value, '93541134780');
    assert.equal(page.cpf.hidden, false);
    assert.deepEqual(page.submittedDocuments(), ['volunteer']);
    page.select('');
    assert.deepEqual(page.submittedDocuments(), []);
});

test('páginas sem formulário de escolha de perfil não sofrem alterações', () => {
    assert.doesNotThrow(() => runInNewContext(script, { document: { querySelectorAll() { return []; } } }));
});
