from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Item, User
from django.db.models import Count

from .utils import get_student, get_teacher

def index(request):
    if request.user.is_authenticated:
        user = request.user
        
        if user.is_teacher:
            context = get_teacher(request)
            return render(request, "index.html", context=context)
            
        elif user.is_student:
            
            context = get_student(request)

            return render(request, "index.html", context=context)
        else:
            return redirect("student_login")
    else:
        return redirect('student_login')
    
@login_required
def market(request):
    products = Item.objects.filter(total__isnull=False)
   
    abs1 = {
        "items": products,
        "isactive":"active",
    }
    abs2 = get_student(request)
   
    context = abs1 | abs2


    return render(request, "market.html", context )
