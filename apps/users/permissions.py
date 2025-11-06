from functools import wraps
from django.shortcuts import redirect
from django.contrib import messages

def superuser_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, 'Debes iniciar sesión.')
            return redirect('login')
        
        if not request.user.is_superuser:
            messages.error(request, 'No tienes permisos para acceder a esta sección.')
            return redirect('dashboard')
        
        return view_func(request, *args, **kwargs)
    return wrapper
