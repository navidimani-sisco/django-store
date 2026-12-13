// components
// text-field backend error messages
function applyServerErrors() {
    customElements.whenDefined('mdui-text-field').then(() => {
        document.querySelectorAll('mdui-text-field[data-server-error]')
            .forEach(field => {
                field.setCustomValidity(field.dataset.serverError);
                field.reportValidity();
            });
    });
}

if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', applyServerErrors);
} else {
    applyServerErrors();
}