from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Category, Order
from .forms import ProductForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, user_passes_test

def is_staff(user):
    return user.is_staff

def home(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    context = {
        'products': products,
        'categories': categories,
    }
    return render(request, 'main/home.html', context)

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'main/register.html', {'form': form})

@user_passes_test(is_staff)
def admin_panel(request):
    if request.method == 'POST':
        product_id = request.POST.get('product_id')
        if product_id:
            product = get_object_or_404(Product, id=product_id)
            form = ProductForm(request.POST, request.FILES, instance=product)
        else:
            form = ProductForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('admin_panel')
    else:
        form = ProductForm()

    products = Product.objects.all()
    orders = Order.objects.all()

    context = {
        'products': products,
        'orders': orders,
        'product_form': form,
    }
    return render(request, 'main/admin-page.html', context)

@user_passes_test(is_staff)
def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        return redirect('admin_panel')
    # This view will be called via AJAX or a form POST, so no need for a confirmation page
    return redirect('admin_panel')