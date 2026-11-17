(() => {
    window.voluntreeInteractions = true;
    const editDialog = document.getElementById('edit-post-dialog');
    const editForm = document.getElementById('edit-post-form');
    const likesDialog = document.getElementById('post-likes-dialog');
    const confirmDialog = document.getElementById('social-confirm-dialog');
    const comments = document.getElementById('comments');
    const commentForm = document.getElementById('comment-form');
    const csrf = () => document.querySelector('[name=csrfmiddlewaretoken]')?.value;
    let likesURL;
    let likesRequest = 0;
    let commentsRequest = 0;

    const showError = (element, message = '') => {
        element.textContent = message;
        element.hidden = !message;
    };
    const notify = (message, failed = false) => {
        const element = document.getElementById('social-status');
        element.textContent = message;
        element.hidden = false;
        element.classList.toggle('text-red-600', failed);
    };
    const api = async (url, options = {}) => {
        const response = await fetch(url, {
            ...options, credentials: 'same-origin',
            headers: {Accept: 'application/json', 'X-CSRFToken': csrf(), ...options.headers},
        });
        if (response.redirected || !response.headers.get('content-type')?.includes('application/json')) {
            throw new Error(response.status === 403 ? 'Você não tem permissão para concluir esta ação.' : 'Não foi possível concluir a ação. Atualize a página e tente novamente.');
        }
        const data = await response.json();
        if (!response.ok) {
            throw new Error(data.error || Object.values(data.errors || {}).flat().join('\n') || 'Não foi possível concluir a ação. Tente novamente.');
        }
        return data;
    };
    const confirmAction = (message) => new Promise((resolve) => {
        document.getElementById('social-confirm-message').textContent = message;
        confirmDialog.returnValue = '';
        confirmDialog.addEventListener('close', () => resolve(confirmDialog.returnValue === 'confirm'), {once: true});
        confirmDialog.showModal();
    });
    const setCommentCount = (count) => {
        comments.querySelector('[data-comment-count]').textContent = count;
        const link = document.querySelector(`[data-post-comments="${comments.dataset.postId}"]`);
        if (link) link.textContent = `${count} ${count === 1 ? 'comentário' : 'comentários'}`;
    };
    const loadComments = async (page) => {
        const sequence = ++commentsRequest;
        const loading = comments.querySelector('[data-comments-loading]');
        const error = comments.querySelector('[data-comments-error]');
        const list = comments.querySelector('[data-comments-list]');
        const url = new URL(comments.dataset.commentsUrl, location.href);
        url.searchParams.set('page', page);
        loading.hidden = false;
        list.setAttribute('aria-busy', 'true');
        showError(error);
        try {
            const data = await api(url);
            if (sequence !== commentsRequest) return;
            list.innerHTML = data.html;
            setCommentCount(data.count);
        } catch (failure) {
            if (sequence === commentsRequest) showError(error, failure.message);
        } finally {
            if (sequence === commentsRequest) {
                loading.hidden = true;
                list.setAttribute('aria-busy', 'false');
            }
        }
    };
    const loadLikes = async (url) => {
        const sequence = ++likesRequest;
        const content = likesDialog.querySelector('[data-likes-content]');
        content.textContent = 'Carregando curtidas...';
        content.setAttribute('aria-busy', 'true');
        try {
            const data = await api(url);
            if (sequence === likesRequest) content.innerHTML = data.html;
        } catch (failure) {
            if (sequence === likesRequest) {
                content.textContent = failure.message;
                const retry = document.createElement('button');
                retry.type = 'button';
                retry.className = 'ml-2 text-emerald-700 underline';
                retry.textContent = 'Tentar novamente';
                retry.addEventListener('click', () => loadLikes(url));
                content.append(retry);
            }
        } finally {
            if (sequence === likesRequest) content.setAttribute('aria-busy', 'false');
        }
    };
    const clearReply = () => {
        commentForm.elements.parent_id.value = '';
        commentForm.querySelector('[data-reply-context]').hidden = true;
        commentForm.querySelector('label').textContent = 'Seu comentário';
        commentForm.querySelector('button').textContent = 'Comentar';
    };

    document.addEventListener('click', async (event) => {
        const close = event.target.closest('[data-close-dialog]');
        if (close) close.closest('dialog').close();
        const toggle = event.target.closest('[data-toggle-comments]');
        if (toggle) {
            const body = document.getElementById('comments-body');
            body.hidden = !body.hidden;
            toggle.setAttribute('aria-expanded', String(!body.hidden));
            toggle.textContent = body.hidden ? 'Mostrar comentários' : 'Ocultar comentários';
        }
        const link = event.target.closest('a');
        if (!link || event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
        if (link.matches('[data-edit-post]')) {
            event.preventDefault();
            const loading = editDialog.querySelector('[data-edit-loading]');
            const error = editDialog.querySelector('[data-edit-error]');
            editForm.action = link.href;
            editForm.reset();
            editForm.querySelectorAll('input,textarea,button[type=submit]').forEach((field) => { field.disabled = true; });
            loading.hidden = false;
            showError(error);
            editDialog.showModal();
            try {
                const post = await api(link.href);
                if (editForm.action !== link.href) return;
                editForm.dataset.postId = post.id;
                editForm.elements.title.value = post.title;
                editForm.elements.content.value = post.content;
                editForm.querySelectorAll('input,textarea,button[type=submit]').forEach((field) => { field.disabled = false; });
                if (editDialog.open) editForm.elements.title.focus();
            } catch (failure) { showError(error, failure.message); }
            finally { loading.hidden = true; }
        } else if (link.matches('[data-post-likes]')) {
            event.preventDefault();
            likesURL = link.href;
            likesDialog.showModal();
            await loadLikes(likesURL);
        } else if (link.closest('#post-likes-dialog nav')) {
            event.preventDefault();
            await loadLikes(new URL(link.getAttribute('href'), likesURL));
        } else if (link.matches('[data-comment-page]')) {
            event.preventDefault();
            await loadComments(link.dataset.commentPage);
        } else if (link.matches('[data-reply-to]') && commentForm) {
            event.preventDefault();
            commentForm.elements.parent_id.value = link.dataset.replyTo;
            commentForm.querySelector('[data-reply-context]').hidden = false;
            commentForm.querySelector('[data-reply-name]').textContent = link.dataset.replyAuthor;
            commentForm.querySelector('[data-reply-preview]').textContent = link.closest('article').querySelector('[data-comment-content]').textContent.slice(0, 140);
            commentForm.querySelector('label').textContent = 'Sua resposta';
            commentForm.querySelector('button').textContent = 'Enviar resposta';
            commentForm.elements.content.focus();
        } else if (link.matches('[data-cancel-reply]')) {
            event.preventDefault();
            clearReply();
        } else if (link.matches('[data-post-comments]') && comments) {
            event.preventDefault();
            const body = document.getElementById('comments-body');
            body.hidden = false;
            const toggleButton = comments.querySelector('[data-toggle-comments]');
            toggleButton.setAttribute('aria-expanded', 'true');
            toggleButton.textContent = 'Ocultar comentários';
            comments.scrollIntoView({block: 'start'});
        } else if (link.href.includes('/posts/') || link.closest('[data-post-list] nav')) {
            const loading = document.querySelector('[data-posts-loading]');
            if (loading) loading.hidden = false;
            document.querySelector('[data-post-list]')?.setAttribute('aria-busy', 'true');
        }
    });

    editForm.addEventListener('submit', async (event) => {
        event.preventDefault();
        const button = editForm.querySelector('button[type=submit]');
        if (button.disabled) return;
        button.disabled = true;
        showError(editDialog.querySelector('[data-edit-error]'));
        try {
            const post = await api(editForm.action, {
                method: 'PATCH', headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({title: editForm.elements.title.value, content: editForm.elements.content.value}),
            });
            const card = document.getElementById(`post-${post.id}`);
            card.querySelector('[data-post-title]').textContent = post.title;
            const content = card.querySelector('[data-post-content]');
            content.textContent = post.content;
            content.classList.remove('clamp-6');
            card.querySelector('[data-expand]').hidden = true;
            card.querySelector('details')?.removeAttribute('open');
            editDialog.close();
            notify('Publicação atualizada.');
        } catch (failure) { showError(editDialog.querySelector('[data-edit-error]'), failure.message); }
        finally { button.disabled = false; }
    });

    document.addEventListener('submit', async (event) => {
        const form = event.target;
        if (!form.matches('[data-like-form], [data-archive-post], [data-delete-comment], #comment-form')) return;
        event.preventDefault();
        const button = form.querySelector('button');
        if (button.disabled) return;
        if (form.matches('[data-archive-post]')) {
            if (!await confirmAction(form.elements.action.value === 'archive' ? 'Arquivar esta publicação? Ela deixará de aparecer no feed.' : 'Restaurar esta publicação?')) return;
        }
        if (form.matches('[data-delete-comment]') && !await confirmAction('Excluir este comentário? As respostas serão mantidas.')) return;
        button.disabled = true;
        try {
            if (form.matches('[data-like-form]')) {
                const card = form.closest('article');
                showError(card.querySelector('[data-like-error]'));
                const state = await api(form.getAttribute('action'), {method: 'POST', body: new FormData(form)});
                button.setAttribute('aria-pressed', String(state.liked));
                button.classList.toggle('bg-rose-50', state.liked);
                button.classList.toggle('text-rose-600', state.liked);
                button.classList.toggle('text-slate-500', !state.liked);
                button.querySelector('svg').setAttribute('fill', state.liked ? 'currentColor' : 'none');
                button.querySelector('[data-like-label]').textContent = state.liked ? 'Descurtir' : 'Curtir';
                card.querySelector('[data-like-count]').textContent = `${state.count} ${state.count === 1 ? 'curtida' : 'curtidas'}`;
                form.elements.action.value = state.liked ? 'unlike' : 'like';
            } else if (form.matches('[data-archive-post]')) {
                const data = await api(form.getAttribute('action'), {method: 'POST', body: new FormData(form)});
                const list = document.querySelector('[data-post-list]');
                if (!list) {
                    window.location.assign(data.redirect_url);
                    return;
                }
                const response = await fetch(window.location.href, {headers: {Accept: 'text/html'}});
                if (!response.ok) throw new Error('Atualize a página para consultar suas publicações.');
                const updated = new DOMParser().parseFromString(await response.text(), 'text/html');
                const updatedList = updated.querySelector('[data-post-list]');
                if (!updatedList) throw new Error('Atualize a página para consultar suas publicações.');
                list.replaceChildren(...updatedList.childNodes);
                for (const selector of ['[data-feed-total]', '[data-author-post-count]']) {
                    const current = document.querySelector(selector);
                    const next = updated.querySelector(selector);
                    if (current && next) current.textContent = next.textContent;
                }
                notify(data.message);
            } else if (form.matches('[data-delete-comment]')) {
                const data = await api(form.getAttribute('action'), {method: 'DELETE'});
                const article = form.closest('article');
                article.textContent = 'Comentário excluído';
                setCommentCount(data.count);
                if (commentForm?.elements.parent_id.value === String(data.id)) clearReply();
                await loadComments(comments.querySelector('[data-comment-page-number]').dataset.commentPageNumber);
            } else {
                showError(comments.querySelector('[data-comments-error]'));
                const data = await api(form.getAttribute('action'), {method: 'POST', body: new FormData(form)});
                form.elements.content.value = '';
                clearReply();
                setCommentCount(data.count);
                await loadComments(data.page);
                document.getElementById(`comment-${data.id}`)?.scrollIntoView({block: 'nearest'});
            }
        } catch (failure) {
            if (form.matches('[data-like-form]')) showError(form.closest('article').querySelector('[data-like-error]'), failure.message);
            else if (form.matches('#comment-form, [data-delete-comment]')) showError(comments.querySelector('[data-comments-error]'), failure.message);
            else notify(failure.message, true);
        } finally { button.disabled = false; }
    });
    window.addEventListener('pageshow', () => {
        const loading = document.querySelector('[data-posts-loading]');
        if (loading) loading.hidden = true;
        document.querySelector('[data-post-list]')?.setAttribute('aria-busy', 'false');
    });
})();
