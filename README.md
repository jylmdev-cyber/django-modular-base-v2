# Django Modular Architecture - Sistema de Gestión

## 📋 Descripción

Sistema web modular y escalable desarrollado con Django 5.0, diseñado para ser reutilizable como base para múltiples proyectos. Incluye autenticación, gestión de usuarios, dashboard con widgets interactivos y una interfaz moderna con Tailwind CSS.

## 🚀 Características

- ✅ **Sistema de Autenticación Completo** - Login/Logout con formularios personalizados
- ✅ **Dashboard Interactivo** - Widgets con estadísticas en tiempo real y gráficos Chart.js
- ✅ **Gestión de Usuarios (CRUD)** - Crear, leer, actualizar y eliminar usuarios
- ✅ **Control de Acceso por Roles** - Permisos para admin y usuarios regulares
- ✅ **Interfaz Moderna** - Diseño responsive con Tailwind CSS y Alpine.js
- ✅ **Base de Datos Flexible** - Soporte para SQLite, PostgreSQL y MySQL
- ✅ **Sidebar Modular** - Navegación expandible y lista para nuevos módulos
- ✅ **Perfil de Usuario Extendido** - Con avatar, teléfono, dirección y biografía

## 🛠️ Stack Tecnológico

### Backend
- Django 5.0.1
- Python 3.12
- SQLite (desarrollo) / PostgreSQL (producción)

### Frontend
- Tailwind CSS 3.x
- Font Awesome 6.5.1
- Alpine.js 3.x
- Chart.js 4.4.1

## 📦 Instalación y Configuración

### 1. Requisitos Previos
- Python 3.10 o superior
- pip (gestor de paquetes de Python)

### 2. El proyecto ya está configurado y funcionando

El entorno virtual está activado y el servidor está corriendo en:
**http://127.0.0.1:8000**

### 3. Credenciales de Acceso

**Usuario Administrador:**
- Username: `admin`
- Password: `admin123`

## 🎯 Uso del Sistema

### Acceso Inicial

1. **Login**: Navega a `http://127.0.0.1:8000/auth/login/`
   - Ingresa las credenciales del administrador
   - Marca "Recordarme" para mantener la sesión activa

2. **Dashboard**: Después del login serás redirigido al dashboard
   - Visualiza estadísticas de usuarios
   - Gráficos interactivos de registros
   - Tabla de últimos usuarios registrados

### Gestión de Usuarios

**Acceso:** Solo disponible para superusuarios (administradores)

1. **Ver Lista de Usuarios**: `http://127.0.0.1:8000/users/`
   - Buscar usuarios por nombre, email o username
   - Ver información básica de todos los usuarios

2. **Crear Usuario**: Click en "Nuevo Usuario"
   - Completar formulario con datos básicos
   - Establecer contraseña segura

3. **Ver Detalles**: Click en el ícono de ojo (👁️)
   - Ver información completa del usuario
   - Datos de perfil y estadísticas

4. **Editar Usuario**: Click en el ícono de editar (✏️)
   - Modificar información del usuario
   - Actualizar perfil (teléfono, dirección, avatar, bio)
   - Cambiar roles y permisos

5. **Eliminar Usuario**: Click en el ícono de eliminar (🗑️)
   - Confirmación antes de eliminar
   - Acción irreversible

### Navegación

- **Sidebar**: Click en el ícono de hamburguesa (☰) para mostrar/ocultar
- **Perfil de Usuario**: Click en tu avatar en la esquina superior derecha
- **Cerrar Sesión**: Menú de usuario → "Cerrar Sesión"

## 📁 Estructura del Proyecto

```
proyecto_base/
├── config/                      # Configuración principal
│   ├── settings.py             # Configuraciones del proyecto
│   ├── urls.py                 # URLs principales
│   ├── wsgi.py                 # WSGI config
│   └── asgi.py                 # ASGI config
│
├── apps/                        # Aplicaciones Django
│   ├── core/                   # App principal (dashboard)
│   ├── authentication/         # Sistema de autenticación
│   └── users/                  # Gestión de usuarios
│
├── templates/                   # Plantillas HTML
│   ├── base_dashboard.html    # Template base con sidebar
│   ├── authentication/        # Templates de login
│   ├── dashboard/             # Templates del dashboard
│   ├── users/                 # Templates CRUD usuarios
│   └── components/            # Componentes reutilizables
│
├── static/                      # Archivos estáticos
│   ├── css/                   # Estilos personalizados
│   └── js/                    # JavaScript personalizado
│
├── media/                       # Archivos subidos
│   └── avatars/               # Avatares de usuarios
│
├── requirements/                # Dependencias
│   ├── base.txt               # Dependencias base
│   ├── dev.txt                # Dependencias de desarrollo
│   └── prod.txt               # Dependencias de producción
│
├── venv/                        # Entorno virtual
├── db.sqlite3                   # Base de datos SQLite
├── manage.py                    # CLI de Django
├── .env                         # Variables de entorno
└── .gitignore                   # Archivos ignorados por Git
```

## 🔧 Configuración Avanzada

### Cambiar Base de Datos

Edita el archivo `.env`:

**Para PostgreSQL:**
```env
DATABASE_ENGINE=postgresql
DB_NAME=nombre_base_datos
DB_USER=usuario
DB_PASSWORD=contraseña
DB_HOST=localhost
DB_PORT=5432
```

**Para MySQL:**
```env
DATABASE_ENGINE=mysql
DB_NAME=nombre_base_datos
DB_USER=usuario
DB_PASSWORD=contraseña
DB_HOST=localhost
DB_PORT=3306
```

Luego ejecuta:
```bash
python manage.py migrate
```

### Agregar Nuevos Módulos

1. **Crear nueva app:**
   ```bash
   cd apps
   django-admin startapp nombre_modulo
   ```

2. **Agregar a INSTALLED_APPS** en `config/settings.py`:
   ```python
   INSTALLED_APPS = [
       # ...
       'apps.nombre_modulo',
   ]
   ```

3. **Crear modelos, vistas, URLs y templates**

4. **Agregar al sidebar** en `templates/components/sidebar.html`

## 📝 Comandos Útiles

```bash
# Activar entorno virtual
.\venv\Scripts\Activate.ps1  # Windows
source venv/bin/activate     # Linux/Mac

# Ejecutar servidor
python manage.py runserver

# Crear migraciones
python manage.py makemigrations

# Aplicar migraciones
python manage.py migrate

# Crear superusuario
python manage.py createsuperuser

# Acceder a shell de Django
python manage.py shell

# Recolectar archivos estáticos
python manage.py collectstatic
```

## 🎨 Personalización

### Cambiar Tema de Colores

Los colores principales se definen en las plantillas usando clases de Tailwind CSS:
- `blue-600` - Color principal
- `green-600` - Color de éxito
- `red-600` - Color de error
- `purple-600` - Color para administradores

### Agregar CSS Personalizado

Edita `static/css/custom.css` para agregar estilos personalizados.

### Modificar JavaScript

Edita `static/js/main.js` para agregar funcionalidad personalizada.

## 🔒 Seguridad

⚠️ **IMPORTANTE:** Antes de pasar a producción:

1. Cambia el `SECRET_KEY` en `.env`
2. Establece `DEBUG=False`
3. Configura `ALLOWED_HOSTS` apropiadamente
4. Usa una base de datos de producción (PostgreSQL/MySQL)
5. Configura HTTPS
6. Actualiza todas las dependencias

## 📚 URLs Disponibles

| URL | Descripción | Acceso |
|-----|-------------|--------|
| `/auth/login/` | Página de login | Público |
| `/auth/logout/` | Cerrar sesión | Autenticado |
| `/dashboard/` | Dashboard principal | Autenticado |
| `/users/` | Lista de usuarios | Superuser |
| `/users/create/` | Crear usuario | Superuser |
| `/users/<id>/` | Detalle de usuario | Superuser |
| `/users/<id>/edit/` | Editar usuario | Superuser |
| `/users/<id>/delete/` | Eliminar usuario | Superuser |
| `/admin/` | Panel de administración Django | Superuser |

## 🐛 Solución de Problemas

### Error: "settings.DATABASES is improperly configured"
- Verifica que el archivo `.env` exista
- Asegúrate de que `DATABASE_ENGINE` esté correctamente configurado

### El servidor no inicia
- Verifica que el entorno virtual esté activado
- Comprueba que todas las dependencias estén instaladas: `pip install -r requirements/dev.txt`

### Error de migraciones
```bash
python manage.py makemigrations
python manage.py migrate
```

### Error "Module not found"
- Asegúrate de que todas las apps estén en `INSTALLED_APPS`
- Verifica la estructura de carpetas

## 📄 Licencia

Este proyecto es código abierto y está disponible bajo la licencia MIT.

## 👥 Contribuciones

Las contribuciones son bienvenidas. Para cambios importantes:
1. Fork el repositorio
2. Crea una rama para tu feature
3. Haz commit de tus cambios
4. Push a la rama
5. Abre un Pull Request

## 📞 Soporte

Para preguntas o soporte, por favor abre un issue en el repositorio.

---

**¡Disfruta construyendo con esta arquitectura modular de Django! 🚀**
