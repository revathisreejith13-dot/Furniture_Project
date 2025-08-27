from django.shortcuts import redirect
from functools import wraps
def session_login_required(view_funct):
    @wraps(view_funct)
    def wrapper(request,*args,**kwargs):
        if 'Username' not in request.session:
            return redirect('Home')
        return view_funct(request, *args, **kwargs)
    return wrapper
