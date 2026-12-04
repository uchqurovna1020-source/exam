from django.shortcuts import render
from .models import Book

# Create your views here.\

def asosiy(request):
    x={}
    return render(request, 'asosiy.html', x)



def kitoblar_uchun(request):
    books=Book.objects.all()
    x={
        'kitoblar':books
    }
    return render(request, 'bookss.html', x)

def kitob_haqida(request):
    kitob = Book.objects.get(title="Python dasturlash asoslari")
    x = {
        'kitob': kitob
    }
    return render(request, 'kitob_malumotlari.html', x)