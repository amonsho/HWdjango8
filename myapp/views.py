from django.shortcuts import render,redirect,get_object_or_404
from .models import User,Product
from .forms import ProductForm



def home(request):
    return render(request,'home.html')

def add_products(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('get_p')
    form = ProductForm()
    return render(request,'cr_products.html',{'form':form})

def list_products(request):
    products = Product.objects.all()

    return render(request,'list.html',{'products':products})

def update_products(request,id):
    product = get_object_or_404(Product,id=id)
    if request.method == 'POST':
        form = ProductForm(request.POST,instance=product)
        if form.is_valid():
            form.save()
            return redirect('get_p')
    form = ProductForm()
    return render(request,'cr_products.html',{'form':form,'product':product})

def delete_products(request,id):
    products = get_object_or_404(Product,id=id)
    products.delete()
    return redirect('get_p')

def details_products(request,id):
    products = get_object_or_404(Product,id=id)
    return render(request,'details_p.html',{'products':products})
    

