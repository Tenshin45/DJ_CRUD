from django.shortcuts import render, redirect, get_object_or_404
from.models import Product
from .forms import ProductForm, CustomUserCreationForm
from django.contrib.auth.forms import UserCreationForm
# Create your views here.
def index(request):
    return render(request, 'index.html')
#R-read-f
def admin(request):
    Products = Product.objects.all()
    return render(request, 'admin_dashboard.html', {'products': Products})
def product_detail(request):
    form = ProductForm(request.POST, request.FILES)
    if form.is_valid():
        form.save()
        form = ProductForm()
        return  redirect('products')
    else:
        form = ProductForm()
    return render(request, 'add_products.html', {'form': form})
def delete_product(request, product_id):
    get_object_or_404(Product, id=product_id).delete()
    return redirect('products')
"""def delete_product(request, product_id):
    product = Product.objects.get(id=product_id)
    product.delete()
    return redirect('products')
"""
def update_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect('products')
    else:
        form = ProductForm(instance=product)
    return render(request, 'add_products.html', {'form': form, 'product': product})
def about(request):
    return render(request, 'about.html')
"""def preview_image(request):
    if request.method == 'POST' and request.FILES.get('image'):
        image = request.FILES['image']
        return render(request, 'preview_image.html', {'image': image})
    return redirect('product_detail')"""
def register_user(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = CustomUserCreationForm()
    return render(request, 'register.html', {'form': form})