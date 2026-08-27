from django.shortcuts import render, redirect, get_object_or_404
from.models import Product
from .forms import ProductForm, CustomUserCreationForm, CustomerloginForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
# Create your views here.
def index(request):
    return render(request, 'index.html')
#R-read-fetch data from database in admin dashboard
@login_required(login_url='login_user')
@user_passes_test(lambda u: u.is_staff, login_url='login_user')
def admin(request):
    Products = Product.objects.all()
    return render(request, 'admin_dashboard.html', {'products': Products})
@login_required(login_url='login_user')
@user_passes_test(lambda u: u.is_staff, login_url='login_user')
def product_detail(request):
    form = ProductForm(request.POST, request.FILES)
    if form.is_valid():
        form.save()
        form = ProductForm()
        return  redirect('products')
    else:
        form = ProductForm()
    return render(request, 'add_products.html', {'form': form})
@login_required(login_url='login_user')
@user_passes_test(lambda u: u.is_staff, login_url='login_user')
def delete_product(request, product_id):
    get_object_or_404(Product, id=product_id).delete()
    return redirect('products')
"""def delete_product(request, product_id):
    product = Product.objects.get(id=product_id)
    product.delete()
    return redirect('products')
"""
@login_required(login_url='login_user')
@user_passes_test(lambda u: u.is_staff, login_url='login_user')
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
def login_user(request):
    if request.method == 'POST':
        form = CustomerloginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('products')
            else:
                 form.add_error(None, 'Invalid username or password')
            if user.is_staff:
                return redirect('products')
            else:
                return redirect('users_dashboard')
    else:
        form = CustomerloginForm()
    return render(request, 'login.html', {'form': form})
@login_required(login_url='login_user')
def users_dashboard(request):
    carousel_products= Product.objects.filter(image__isnull=False).exclude(image__exact='')[:3]
    products= Product.objects.all()
    return render(request, 'users/users_dashboard.html', {'products': products, 'carousel_products':carousel_products})
@login_required(login_url='login_user')
def logout_user(request):
    logout(request)
    return redirect('index')