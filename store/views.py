
from django.shortcuts import render, get_object_or_404, redirect
from decimal import Decimal
from django.views.decorators.http import require_POST
from .models import Product, Category


def home(request):
    products = Product.objects.filter(available=True)
    categories = Category.objects.all()

    context = {
        'products': products,
        'categories': categories,
    }

    return render(request, 'store/home.html', context)


def product_detail(request, product_id):
    product = get_object_or_404(
        Product,
        id=product_id,
        available=True
    )

    return render(
        request,
        'store/product_detail.html',
        {'product': product}
    )
@require_POST
def add_to_cart(request, product_id):
    product = get_object_or_404(
        Product,
        id=product_id,
        available=True
    )

    if product.stock < 1:
        return redirect('product_detail', product_id=product.id)

    cart = request.session.get('cart', {})

    product_id = str(product.id)

    current_quantity = cart.get(product_id, 0)

    if current_quantity < product.stock:
        cart[product_id] = current_quantity + 1

    request.session['cart'] = cart

    return redirect('cart')


def cart_view(request):
    cart = request.session.get('cart', {})

    products = Product.objects.filter(
        id__in=cart.keys(),
        available=True
    )

    cart_items = []
    total = Decimal('0.00')

    for product in products:
        quantity = int(cart[str(product.id)])

        subtotal = product.price * quantity
        total += subtotal

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal,
        })

    context = {
        'cart_items': cart_items,
        'total': total,
    }

    return render(request, 'store/cart.html', context)


# Create your views here.
