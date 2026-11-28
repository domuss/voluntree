(() => {
    const button = document.getElementById('copiar-chave-pix');
    const status = document.getElementById('status-copia-pix');
    const key = JSON.parse(document.getElementById('chave-pix').textContent);

    button.addEventListener('click', async () => {
        button.disabled = true;
        status.textContent = '';
        try {
            await navigator.clipboard.writeText(key);
            status.textContent = 'Chave Pix copiada.';
        } catch {
            status.textContent = 'Não foi possível copiar a chave Pix. Selecione a chave para copiá-la manualmente.';
        } finally {
            button.disabled = false;
        }
    });

    document.getElementById('copia-pix').hidden = false;
})();
