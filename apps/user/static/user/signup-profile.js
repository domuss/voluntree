(() => {
    document.querySelectorAll('[data-profile-signup]').forEach((form) => {
        const profile = form.querySelector('[name="profile_type"]');
        if (!profile) return;
        const documents = form.querySelectorAll('[data-profile-document]');

        const syncDocuments = () => {
            documents.forEach((field) => {
                const active = field.dataset.profileDocument === profile.value;
                const input = field.querySelector('input');
                field.hidden = !active;
                field.toggleAttribute('data-profile-document-active', active);
                input.disabled = !active;
                input.required = active;
                if (!active) {
                    field.classList.remove('is-invalid');
                    input.setAttribute('aria-invalid', 'false');
                }
            });
        };

        profile.addEventListener('change', syncDocuments);
        syncDocuments();
    });
})();
