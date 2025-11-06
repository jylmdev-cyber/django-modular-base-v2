/**
 * Sistema de Utilidades JavaScript
 * Funcionalidades modernas para el dashboard
 */

// ========================================
// CONFIRMACIONES Y DIÁLOGOS
// ========================================

/**
 * Confirmación de eliminación mejorada
 * @param {string} message - Mensaje personalizado
 * @returns {boolean}
 */
function confirmDelete(message) {
    return confirm(message || '¿Estás seguro de que deseas eliminar este elemento?');
}

/**
 * Confirmación personalizada con estilos modernos
 * @param {Object} options - Opciones del diálogo
 */
function customConfirm(options = {}) {
    const {
        title = '¿Estás seguro?',
        message = '¿Deseas continuar con esta acción?',
        confirmText = 'Confirmar',
        cancelText = 'Cancelar',
        type = 'warning'
    } = options;

    // En el futuro se puede implementar un modal personalizado
    // Por ahora usa el confirm nativo
    return confirm(`${title}\n\n${message}`);
}

// ========================================
// NOTIFICACIONES Y ALERTS
// ========================================

/**
 * Auto-hide alerts con animación suave
 */
function initAutoHideAlerts() {
    const alerts = document.querySelectorAll('[data-alert], .alert');
    alerts.forEach(alert => {
        const duration = parseInt(alert.getAttribute('data-duration')) || 5000;

        // Agregar animación de entrada
        alert.classList.add('fade-in-down');

        setTimeout(() => {
            alert.style.transition = 'all 0.3s ease-out';
            alert.style.opacity = '0';
            alert.style.transform = 'translateY(-10px)';
            setTimeout(() => alert.remove(), 300);
        }, duration);
    });
}

/**
 * Crear notificación toast
 * @param {string} message - Mensaje a mostrar
 * @param {string} type - Tipo: success, error, warning, info
 * @param {number} duration - Duración en ms
 */
function showToast(message, type = 'info', duration = 3000) {
    const toast = document.createElement('div');
    toast.className = `alert alert-${type} fixed top-4 right-4 z-50 min-w-[300px] shadow-2xl fade-in-right`;
    toast.setAttribute('role', 'alert');

    const icons = {
        success: 'fa-check-circle',
        error: 'fa-exclamation-circle',
        warning: 'fa-exclamation-triangle',
        info: 'fa-info-circle'
    };

    toast.innerHTML = `
        <div class="flex items-center gap-3">
            <i class="fas ${icons[type]} text-lg"></i>
            <span>${message}</span>
            <button onclick="this.parentElement.parentElement.remove()" class="ml-auto text-xl hover:opacity-70">&times;</button>
        </div>
    `;

    document.body.appendChild(toast);

    setTimeout(() => {
        toast.style.opacity = '0';
        toast.style.transform = 'translateX(20px)';
        setTimeout(() => toast.remove(), 300);
    }, duration);
}

// ========================================
// FORMULARIOS
// ========================================

/**
 * Validación de formularios en tiempo real
 */
function initFormValidation() {
    const forms = document.querySelectorAll('form[data-validate]');

    forms.forEach(form => {
        const inputs = form.querySelectorAll('input[required], textarea[required], select[required]');

        inputs.forEach(input => {
            input.addEventListener('blur', function() {
                validateInput(this);
            });

            input.addEventListener('input', function() {
                if (this.classList.contains('border-red-500')) {
                    validateInput(this);
                }
            });
        });

        form.addEventListener('submit', function(e) {
            let isValid = true;
            inputs.forEach(input => {
                if (!validateInput(input)) {
                    isValid = false;
                }
            });

            if (!isValid) {
                e.preventDefault();
                showToast('Por favor, corrige los errores en el formulario', 'error');
            }
        });
    });
}

/**
 * Validar un input individual
 * @param {HTMLElement} input
 * @returns {boolean}
 */
function validateInput(input) {
    const value = input.value.trim();
    let isValid = true;
    let message = '';

    // Validación básica de required
    if (input.hasAttribute('required') && !value) {
        isValid = false;
        message = 'Este campo es obligatorio';
    }

    // Validación de email
    if (input.type === 'email' && value) {
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (!emailRegex.test(value)) {
            isValid = false;
            message = 'Ingresa un email válido';
        }
    }

    // Validación de longitud mínima
    const minLength = input.getAttribute('minlength');
    if (minLength && value.length < parseInt(minLength)) {
        isValid = false;
        message = `Mínimo ${minLength} caracteres`;
    }

    // Aplicar estilos
    if (!isValid) {
        input.classList.add('border-red-500', 'focus:border-red-500');
        input.classList.remove('border-gray-300');
        showInputError(input, message);
    } else {
        input.classList.remove('border-red-500', 'focus:border-red-500');
        input.classList.add('border-gray-300');
        removeInputError(input);
    }

    return isValid;
}

/**
 * Mostrar error en input
 */
function showInputError(input, message) {
    removeInputError(input);
    const error = document.createElement('p');
    error.className = 'text-red-500 text-sm mt-1 error-message';
    error.textContent = message;
    input.parentElement.appendChild(error);
}

/**
 * Remover error de input
 */
function removeInputError(input) {
    const error = input.parentElement.querySelector('.error-message');
    if (error) error.remove();
}

// ========================================
// LOADING STATES
// ========================================

/**
 * Mostrar spinner de carga en un botón
 * @param {HTMLElement} button
 */
function showButtonLoading(button) {
    if (button.hasAttribute('data-loading')) return;

    button.setAttribute('data-loading', 'true');
    button.setAttribute('data-original-text', button.innerHTML);
    button.disabled = true;
    button.style.opacity = '0.7';
    button.innerHTML = `
        <span class="spinner mr-2"></span>
        Cargando...
    `;
}

/**
 * Ocultar spinner de carga en un botón
 * @param {HTMLElement} button
 */
function hideButtonLoading(button) {
    if (!button.hasAttribute('data-loading')) return;

    button.removeAttribute('data-loading');
    button.disabled = false;
    button.style.opacity = '1';
    button.innerHTML = button.getAttribute('data-original-text');
    button.removeAttribute('data-original-text');
}

/**
 * Crear overlay de carga global
 */
function showGlobalLoading(message = 'Cargando...') {
    if (document.getElementById('global-loading')) return;

    const overlay = document.createElement('div');
    overlay.id = 'global-loading';
    overlay.className = 'fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 fade-in';
    overlay.innerHTML = `
        <div class="bg-white rounded-lg p-6 flex flex-col items-center gap-4 scale-in">
            <div class="spinner" style="width: 3rem; height: 3rem; border-width: 4px;"></div>
            <p class="text-gray-700 font-semibold">${message}</p>
        </div>
    `;
    document.body.appendChild(overlay);
}

/**
 * Ocultar overlay de carga global
 */
function hideGlobalLoading() {
    const overlay = document.getElementById('global-loading');
    if (overlay) {
        overlay.style.opacity = '0';
        setTimeout(() => overlay.remove(), 300);
    }
}

// ========================================
// COPIAR AL PORTAPAPELES
// ========================================

/**
 * Copiar texto al portapapeles
 * @param {string} text
 * @param {string} successMessage
 */
async function copyToClipboard(text, successMessage = 'Copiado al portapapeles') {
    try {
        await navigator.clipboard.writeText(text);
        showToast(successMessage, 'success', 2000);
    } catch (err) {
        showToast('Error al copiar', 'error');
        console.error('Error al copiar:', err);
    }
}

/**
 * Inicializar botones de copiar
 */
function initCopyButtons() {
    const buttons = document.querySelectorAll('[data-copy]');
    buttons.forEach(button => {
        button.addEventListener('click', function() {
            const text = this.getAttribute('data-copy');
            copyToClipboard(text);
        });
    });
}

// ========================================
// BÚSQUEDA Y FILTROS
// ========================================

/**
 * Búsqueda en tabla en tiempo real
 * @param {string} inputId - ID del input de búsqueda
 * @param {string} tableId - ID de la tabla
 */
function initTableSearch(inputId, tableId) {
    const input = document.getElementById(inputId);
    const table = document.getElementById(tableId);

    if (!input || !table) return;

    input.addEventListener('input', function() {
        const searchTerm = this.value.toLowerCase();
        const rows = table.querySelectorAll('tbody tr');

        rows.forEach(row => {
            const text = row.textContent.toLowerCase();
            row.style.display = text.includes(searchTerm) ? '' : 'none';
        });
    });
}

// ========================================
// UTILIDADES GENERALES
// ========================================

/**
 * Debounce para funciones
 * @param {Function} func
 * @param {number} wait
 */
function debounce(func, wait = 300) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

/**
 * Formatear fecha
 * @param {Date|string} date
 * @returns {string}
 */
function formatDate(date) {
    const d = new Date(date);
    return d.toLocaleDateString('es-ES', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
    });
}

/**
 * Scroll suave a elemento
 * @param {string} selector
 */
function smoothScrollTo(selector) {
    const element = document.querySelector(selector);
    if (element) {
        element.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
}

// ========================================
// DARK MODE (Preparado para futuro)
// ========================================

/**
 * Toggle dark mode
 */
function toggleDarkMode() {
    document.documentElement.classList.toggle('dark');
    const isDark = document.documentElement.classList.contains('dark');
    localStorage.setItem('darkMode', isDark);
}

/**
 * Inicializar dark mode desde localStorage
 */
function initDarkMode() {
    const isDark = localStorage.getItem('darkMode') === 'true';
    if (isDark) {
        document.documentElement.classList.add('dark');
    }
}

// ========================================
// INICIALIZACIÓN
// ========================================

document.addEventListener('DOMContentLoaded', function() {
    // Inicializar todas las funcionalidades
    initAutoHideAlerts();
    initFormValidation();
    initCopyButtons();
    initDarkMode();

    // Inicializar búsqueda en tablas si existen
    const searchInput = document.querySelector('[data-search-table]');
    if (searchInput) {
        const tableId = searchInput.getAttribute('data-search-table');
        initTableSearch(searchInput.id, tableId);
    }

    console.log('✨ Sistema de utilidades JavaScript cargado correctamente');
});

// Exponer funciones globalmente
window.confirmDelete = confirmDelete;
window.customConfirm = customConfirm;
window.showToast = showToast;
window.copyToClipboard = copyToClipboard;
window.showButtonLoading = showButtonLoading;
window.hideButtonLoading = hideButtonLoading;
window.showGlobalLoading = showGlobalLoading;
window.hideGlobalLoading = hideGlobalLoading;
window.toggleDarkMode = toggleDarkMode;
