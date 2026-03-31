from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from .models import Product, Cart, Order, OrderItem


# 🏠 Home
def home(request):
    return render(request, 'home.html')


# 📝 Registration
def registration(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            return render(request, 'registration.html', {
                'error': 'Username already exists'
            })

        User.objects.create_user(username=username, password=password)

        return render(request, "show_creditantals.html", {
            'username': username,
            'password': password
        })

    return render(request, 'registration.html')


# 🔐 Login
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('products')
        else:
            return render(request, 'login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'login.html')


# 🛍️ Products
def products(request):
    products_list = Product.objects.all()
    return render(request, 'products.html', {'products': products_list})


# 🛒 Add to Cart (FIXED)
@login_required
def add_to_cart(request, id):
    product = get_object_or_404(Product, id=id)

    item, created = Cart.objects.get_or_create(
        user=request.user,
        product=product
    )

    if not created:
        item.quantity += 1
        item.save()

    return redirect('cart')


# 🛒 Cart Page (NEW)
@login_required
def cart(request):
    items = Cart.objects.filter(user=request.user)

    total = sum(item.product.price * item.quantity for item in items)

    return render(request, 'cart.html', {
        'items': items,
        'total': total
    })


# ❌ Remove Item (FIXED)
@login_required
def remove_item(request, id):
    item = get_object_or_404(Cart, id=id)

    item.delete()
    return redirect('cart')


# ℹ️ About
def about(request):
    return render(request, 'about_us.html')


# 📞 Contact
def contact(request):
    return render(request, 'contact_us.html')


# 💳 Checkout (UPGRADED)
@login_required
def checkout(request):
    items = Cart.objects.filter(user=request.user)
    total = sum(item.product.price * item.quantity for item in items)

    if request.method == "POST":
        order = Order.objects.create(user=request.user, total_price=total)

        # Save each item
        for item in items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity
            )

        items.delete()  # clear cart

        return redirect('order_success')

    return render(request, 'checkout.html', {
        'items': items,
        'total': total
    })


# ✅ Order Success
def order_success(request):
    return render(request, 'order_success.html')