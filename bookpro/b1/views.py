from django.shortcuts import render,redirect
from b1.models import Book

# Create your views here.
def index(request):
    return render(request,"index.html")

def registration(request):
    return render(request,"registration.html")

def insert(request):
    title=request.POST.get('title')
    author_name=request.POST.get('author_name')
    discription=request.POST.get('discription')
    price=request.POST.get('price')
    s=Book(title=title,author_name=author_name,discription=discription,price=price)
    s.save()
    return render(request,"registration.html",{})

def display(request):
    res=Book.objects.all()
    return render(request,"display.html",{"res":res})

def delete(request,id):
    res=Book.objects.get(id=id)
    res.delete()
    return redirect('/display')

def edit(request,id):
    res=Book.objects.get(id=id)
    return render(request,"edit.html",{"res":res})

def edit1(request,id):
        title=request.POST.get('title')
        author_name=request.POST.get('author_name')
        discription=request.POST.get('discription')
        price=request.POST.get('price')
        res=Book.objects.get(id=id)
        res.title=title
        res.author_name=author_name
        res.discription=discription
        res.price=price
        res.save()
        return redirect('display')