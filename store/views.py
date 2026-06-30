from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product, Order, OrderItem, Category

def home(request):
    products = Product.objects.filter(stock__gt=0)
    categories = Category.objects.all()
    category_id = request.GET.get('category')
    if category_id:
        products = products.filter(category_id=category_id)
    return render(request, 'store/home.html', {'products': products, 'categories': categories})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'store/product_detail.html', {'product': product})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'store/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'store/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('home')

@login_required
def cart(request):
    order, created = Order.objects.get_or_create(user=request.user, status='pending')
    items = order.items.all()
    total = sum(item.price * item.quantity for item in items)
    return render(request, 'store/cart.html', {'order': order, 'items': items, 'total': total})

@login_required
def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk)
    order, created = Order.objects.get_or_create(user=request.user, status='pending')
    item, item_created = OrderItem.objects.get_or_create(order=order, product=product,
                                                          defaults={'price': product.price})
    if not item_created:
        item.quantity += 1
        item.save()
    messages.success(request, f'"{product.name}" added to cart!')
    return redirect('cart')

@login_required
def remove_from_cart(request, pk):
    item = get_object_or_404(OrderItem, pk=pk, order__user=request.user)
    item.delete()
    return redirect('cart')

@login_required
def checkout(request):
    order = Order.objects.filter(user=request.user, status='pending').first()
    if not order:
        return redirect('home')
    items = order.items.all()
    total = sum(item.price * item.quantity for item in items)
    if request.method == 'POST':
        order.total_price = total
        order.status = 'processing'
        order.save()
        messages.success(request, 'Order placed successfully!')
        return redirect('home')
    return render(request, 'store/checkout.html', {'order': order, 'items': items, 'total': total})

@login_required
def orders(request):
    user_orders = Order.objects.filter(user=request.user).exclude(status='pending').order_by('-created_at')
    return render(request, 'store/orders.html', {'orders': user_orders})