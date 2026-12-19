// components
// text-field backend error messages
function applyServerErrors() {
    customElements.whenDefined('mdui-text-field').then(() => {
        document.querySelectorAll('mdui-text-field[data-server-error]')
            .forEach(field => {
                const error = field.dataset.serverError;

                field.setCustomValidity(error);
                field.reportValidity();

                field.addEventListener('input', () => {
                    field.setCustomValidity('');
                });
            });
    });
}

if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', applyServerErrors);
} else {
    applyServerErrors();
}