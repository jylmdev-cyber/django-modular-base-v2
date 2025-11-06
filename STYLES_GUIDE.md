# 🎨 Guía de Estilos del Sistema

Esta guía documenta el sistema de estilos mejorado implementado en el proyecto Django Modular Base.

## 📋 Tabla de Contenidos

1. [Sistema de Diseño](#sistema-de-diseño)
2. [Variables CSS](#variables-css)
3. [Componentes](#componentes)
4. [Animaciones](#animaciones)
5. [Utilidades JavaScript](#utilidades-javascript)
6. [Ejemplos de Uso](#ejemplos-de-uso)

---

## 🎯 Sistema de Diseño

El proyecto utiliza un sistema de diseño moderno basado en:

- **Tailwind CSS 3.x**: Framework CSS utility-first
- **Alpine.js 3.x**: Framework JavaScript ligero para interactividad
- **Font Awesome 6.5**: Librería de iconos
- **CSS Custom Properties**: Variables CSS para consistencia

### Colores Principales

```css
--color-primary: #2563eb (Azul)
--color-secondary: #7c3aed (Púrpura)
--color-success: #10b981 (Verde)
--color-warning: #f59e0b (Naranja)
--color-danger: #ef4444 (Rojo)
--color-info: #3b82f6 (Azul claro)
```

---

## 🔧 Variables CSS

### Espaciado

```css
--spacing-xs: 0.25rem    /* 4px */
--spacing-sm: 0.5rem     /* 8px */
--spacing-md: 1rem       /* 16px */
--spacing-lg: 1.5rem     /* 24px */
--spacing-xl: 2rem       /* 32px */
--spacing-2xl: 3rem      /* 48px */
--spacing-3xl: 4rem      /* 64px */
```

### Bordes

```css
--border-radius-sm: 0.375rem   /* 6px */
--border-radius-md: 0.5rem     /* 8px */
--border-radius-lg: 0.75rem    /* 12px */
--border-radius-xl: 1rem       /* 16px */
--border-radius-2xl: 1.5rem    /* 24px */
--border-radius-full: 9999px   /* Circular */
```

### Sombras

```css
--shadow-sm: Sombra pequeña
--shadow-md: Sombra mediana
--shadow-lg: Sombra grande
--shadow-xl: Sombra extra grande
--shadow-2xl: Sombra 2XL
```

### Transiciones

```css
--transition-fast: 150ms ease-in-out
--transition-base: 200ms ease-in-out
--transition-slow: 300ms ease-in-out
```

---

## 🧩 Componentes

### Cards

```html
<!-- Card básica -->
<div class="card p-6">
    <h3 class="text-xl font-bold mb-2">Título</h3>
    <p class="text-gray-600">Contenido de la card</p>
</div>

<!-- Card elevada -->
<div class="card card-elevated p-6">
    <p>Card con sombra más prominente</p>
</div>
```

**Características:**
- Efecto hover con elevación
- Transiciones suaves
- Sombras variables

### Botones

```html
<!-- Botones con clases personalizadas -->
<button class="btn btn-primary">
    <i class="fas fa-save mr-2"></i>
    Guardar
</button>

<button class="btn btn-secondary">Secundario</button>
<button class="btn btn-success">Éxito</button>
<button class="btn btn-danger">Peligro</button>
```

**Características:**
- Estados hover y active
- Transiciones suaves
- Elevación en hover

### Inputs

```html
<input type="text" class="input" placeholder="Escribe aquí...">
```

**Características:**
- Focus ring con color primary
- Transiciones suaves
- Border highlight en hover

### Badges

```html
<span class="badge badge-primary">Nuevo</span>
<span class="badge badge-success">Activo</span>
<span class="badge badge-warning">Pendiente</span>
<span class="badge badge-danger">Inactivo</span>
```

### Alerts

```html
<div class="alert alert-success">
    <i class="fas fa-check-circle"></i>
    <span>Operación exitosa</span>
</div>

<div class="alert alert-warning">
    <i class="fas fa-exclamation-triangle"></i>
    <span>Advertencia importante</span>
</div>

<div class="alert alert-danger">
    <i class="fas fa-exclamation-circle"></i>
    <span>Error en la operación</span>
</div>

<div class="alert alert-info">
    <i class="fas fa-info-circle"></i>
    <span>Información relevante</span>
</div>
```

### Tablas

```html
<table class="table">
    <thead>
        <tr>
            <th>Columna 1</th>
            <th>Columna 2</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Dato 1</td>
            <td>Dato 2</td>
        </tr>
    </tbody>
</table>
```

**Características:**
- Efecto hover en filas
- Encabezados con fondo
- Bordes suaves

### Loading Spinner

```html
<div class="spinner"></div>
```

### Tooltips

```html
<button data-tooltip="Este es un tooltip">
    Hover sobre mí
</button>
```

---

## ✨ Animaciones

### Animaciones Disponibles

```html
<!-- Fade In -->
<div class="fade-in">Aparece con fade</div>

<!-- Fade In Down -->
<div class="fade-in-down">Aparece desde arriba</div>

<!-- Fade In Up -->
<div class="fade-in-up">Aparece desde abajo</div>

<!-- Slide In Right -->
<div class="slide-in-right">Desliza desde la derecha</div>

<!-- Slide In Left -->
<div class="slide-in-left">Desliza desde la izquierda</div>

<!-- Scale In -->
<div class="scale-in">Escala al aparecer</div>

<!-- Pulse -->
<div class="pulse">Pulsa continuamente</div>

<!-- Spin -->
<div class="spin">Gira continuamente</div>

<!-- Bounce -->
<div class="bounce">Rebota continuamente</div>
```

### Tailwind Animations

También puedes usar las animaciones configuradas en Tailwind:

```html
<div class="animate-fade-in">...</div>
<div class="animate-slide-in-right">...</div>
```

---

## 🚀 Utilidades JavaScript

### Notificaciones Toast

```javascript
// Mostrar notificación
showToast('Operación exitosa', 'success');
showToast('Error en la operación', 'error');
showToast('Advertencia', 'warning', 5000); // duración personalizada
```

**Tipos:** `success`, `error`, `warning`, `info`

### Confirmaciones

```javascript
// Confirmación básica
if (confirmDelete('¿Eliminar este usuario?')) {
    // Realizar acción
}

// Confirmación personalizada
if (customConfirm({
    title: '¿Estás seguro?',
    message: 'Esta acción no se puede deshacer',
    type: 'warning'
})) {
    // Realizar acción
}
```

### Loading States

```javascript
// Botón con loading
const btn = document.getElementById('miBoton');
showButtonLoading(btn);

// Hacer petición...
await fetch('/api/endpoint');

hideButtonLoading(btn);
```

```javascript
// Loading global
showGlobalLoading('Procesando...');

// Hacer operación...
await procesarDatos();

hideGlobalLoading();
```

### Copiar al Portapapeles

```javascript
// Copiar texto
copyToClipboard('Texto a copiar', 'Copiado exitosamente');
```

```html
<!-- Con atributo data -->
<button data-copy="Texto a copiar">
    <i class="fas fa-copy"></i>
    Copiar
</button>
```

### Validación de Formularios

```html
<!-- Agregar data-validate al formulario -->
<form data-validate method="post">
    <input type="text" name="username" required minlength="3">
    <input type="email" name="email" required>
    <button type="submit">Enviar</button>
</form>
```

La validación se activa automáticamente en:
- Campos required
- Campos de tipo email
- Campos con minlength

### Búsqueda en Tablas

```html
<input
    type="text"
    id="searchInput"
    data-search-table="miTabla"
    placeholder="Buscar..."
>

<table id="miTabla">
    <!-- contenido de la tabla -->
</table>
```

### Utilidades Adicionales

```javascript
// Debounce
const buscar = debounce((termino) => {
    // Lógica de búsqueda
}, 300);

// Formatear fecha
const fechaFormateada = formatDate(new Date());
// Resultado: "6 de noviembre de 2025"

// Scroll suave
smoothScrollTo('#seccion');

// Dark mode
toggleDarkMode();
```

---

## 📝 Ejemplos de Uso

### Card con Estadística

```html
<div class="card p-6 fade-in">
    <div class="flex items-center justify-between mb-2">
        <h3 class="text-gray-500 text-sm font-semibold">Total Usuarios</h3>
        <i class="fas fa-users text-blue-500 text-xl"></i>
    </div>
    <p class="text-3xl font-bold text-gray-800">1,234</p>
    <p class="text-sm text-green-500 mt-2">
        <i class="fas fa-arrow-up"></i> +12% este mes
    </p>
</div>
```

### Formulario con Validación

```html
<form data-validate method="post" class="space-y-4">
    {% csrf_token %}

    <div>
        <label class="block text-gray-700 font-semibold mb-2">
            Nombre de Usuario
        </label>
        <input
            type="text"
            name="username"
            class="input"
            required
            minlength="3"
            placeholder="Ingresa tu usuario"
        >
    </div>

    <div>
        <label class="block text-gray-700 font-semibold mb-2">
            Email
        </label>
        <input
            type="email"
            name="email"
            class="input"
            required
            placeholder="tu@email.com"
        >
    </div>

    <button type="submit" class="btn btn-primary w-full">
        <i class="fas fa-save mr-2"></i>
        Guardar
    </button>
</form>
```

### Tabla con Búsqueda

```html
<div class="card p-6">
    <div class="mb-4">
        <input
            type="text"
            id="searchUsers"
            data-search-table="usersTable"
            class="input"
            placeholder="Buscar usuarios..."
        >
    </div>

    <table id="usersTable" class="table">
        <thead>
            <tr>
                <th>Nombre</th>
                <th>Email</th>
                <th>Estado</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td>Juan Pérez</td>
                <td>juan@example.com</td>
                <td><span class="badge badge-success">Activo</span></td>
            </tr>
            <!-- más filas... -->
        </tbody>
    </table>
</div>
```

### Botón con Loading

```html
<button
    class="btn btn-primary"
    onclick="handleSubmit(this)"
>
    Procesar
</button>

<script>
async function handleSubmit(btn) {
    showButtonLoading(btn);

    try {
        const response = await fetch('/api/process', {
            method: 'POST'
        });

        if (response.ok) {
            showToast('Procesado exitosamente', 'success');
        } else {
            showToast('Error al procesar', 'error');
        }
    } catch (error) {
        showToast('Error de conexión', 'error');
    } finally {
        hideButtonLoading(btn);
    }
}
</script>
```

---

## 🎨 Efectos Especiales

### Glass Effect

```html
<div class="glass p-6 rounded-xl">
    <h3 class="text-xl font-bold">Efecto cristal</h3>
    <p>Contenido con backdrop blur</p>
</div>
```

### Gradientes

```html
<!-- Gradient de fondo -->
<div class="gradient-primary p-6 rounded-xl text-white">
    Fondo con gradiente
</div>

<!-- Texto con gradiente -->
<h1 class="text-gradient text-4xl font-bold">
    Texto con Gradiente
</h1>
```

### Skeleton Loaders

```html
<div class="skeleton h-4 w-full mb-2"></div>
<div class="skeleton h-4 w-3/4 mb-2"></div>
<div class="skeleton h-4 w-1/2"></div>
```

---

## 🛠️ Personalización

### Cambiar Colores Principales

Edita las variables en `static/css/custom.css`:

```css
:root {
    --color-primary: #tu-color;
    --color-secondary: #tu-color;
}
```

### Agregar Nuevas Animaciones

```css
@keyframes miAnimacion {
    from { /* estado inicial */ }
    to { /* estado final */ }
}

.mi-animacion {
    animation: miAnimacion 0.3s ease-in-out;
}
```

### Extender Componentes

```css
/* Variación de botón */
.btn-outline {
    background: transparent;
    border: 2px solid var(--color-primary);
    color: var(--color-primary);
}

.btn-outline:hover {
    background: var(--color-primary);
    color: white;
}
```

---

## 📱 Responsividad

Todos los componentes están optimizados para ser responsive usando breakpoints de Tailwind:

- `sm:` - 640px y más
- `md:` - 768px y más
- `lg:` - 1024px y más
- `xl:` - 1280px y más

Ejemplo:

```html
<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
    <!-- Cards responsivas -->
</div>
```

---

## ⚡ Performance

### Optimizaciones Implementadas

1. **Transiciones aceleradas por GPU** usando `transform`
2. **Debounce** en búsquedas y validaciones
3. **Lazy initialization** de componentes
4. **Animaciones CSS** en lugar de JavaScript cuando es posible
5. **Event delegation** para eventos dinámicos

---

## 🔮 Futuras Mejoras

- [ ] Implementar dark mode completo
- [ ] Migrar de CDN a Tailwind local con build process
- [ ] Agregar más componentes (modales, dropdowns, etc.)
- [ ] Crear variantes de componentes
- [ ] Implementar sistema de temas
- [ ] Agregar tests para JavaScript

---

## 📚 Referencias

- [Tailwind CSS Documentation](https://tailwindcss.com/docs)
- [Alpine.js Documentation](https://alpinejs.dev/)
- [Font Awesome Icons](https://fontawesome.com/icons)
- [CSS Custom Properties](https://developer.mozilla.org/en-US/docs/Web/CSS/Using_CSS_custom_properties)

---

**Última actualización:** Noviembre 2025
