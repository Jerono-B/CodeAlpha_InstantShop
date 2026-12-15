from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import ProductSerializer, CategorySerializer, RegisterSerializer
from django.shortcuts import render, get_object_or_404, redirect
from decimal import Decimal
from django.views.decorators.http import require_POST
from .models import Product, Category
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, authenticate
from rest_framework.authtoken.models import Token
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.decorators import permission_classes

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
def remove_from_cart(request, product_id):
    if request.method == 'POST':
        cart = request.session.get('cart', {})

        product_id = str(product_id)

        if product_id in cart:
            del cart[product_id]

        request.session['cart'] = cart

    return redirect('cart')
def checkout_selection(request):
    if request.method != 'POST':
        return redirect('cart')

    cart = request.session.get('cart', {})

    selected_ids = request.POST.getlist('selected_products')

    if not selected_ids:
        return redirect('cart')

    # Only allow products that are already in the cart
    selected_ids = set(selected_ids).intersection(cart.keys())

    if not selected_ids:
        return redirect('cart')

    products = Product.objects.filter(
        id__in=selected_ids,
        available=True
    )

    selected_items = []
    total = Decimal('0.00')

    for product in products:
        quantity = int(cart[str(product.id)])

        subtotal = product.price * quantity
        total += subtotal

        selected_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal,
        })

    context = {
        'selected_items': selected_items,
        'total': total,
    }

    return render(request, 'store/checkout.html', context)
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

@api_view(['GET'])
def product_list_api(request):
    products = Product.objects.filter(available=True)

    serializer = ProductSerializer(products, many=True)

    return Response(serializer.data)
@api_view(['GET'])
def category_list_api(request):
    categories = Category.objects.all()

    serializer = CategorySerializer(categories, many=True)

    return Response(serializer.data)

@api_view(['GET'])
def product_detail_api(request, product_id):
    product = Product.objects.filter(
        id=product_id,
        available=True
    ).first()

    if product is None:
        return Response(
            {"error": "Product not found"},
            status=404
        )

    serializer = ProductSerializer(product)
    return Response(serializer.data)

@api_view(['POST'])
@permission_classes([AllowAny])
def register_api(request):
    serializer = RegisterSerializer(data=request.data)

    if serializer.is_valid():
        user = serializer.save()
        token, created = Token.objects.get_or_create(user=user)

        return Response({
            'message': 'Account created successfully.',
            'token': token.key,
            'user_id': user.id,
            'username': user.username,
        }, status=status.HTTP_201_CREATED)

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )

@api_view(['POST'])
@permission_classes([AllowAny])
def login_api(request):
    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(
        request,
        username=username,
        password=password
    )

    if user is not None:
        token, created = Token.objects.get_or_create(user=user)

        return Response({
            'message': 'Login successful.',
            'token': token.key,
            'user_id': user.id,
            'username': user.username,
        })

    return Response(
        {'error': 'Invalid username or password.'},
        status=status.HTTP_401_UNAUTHORIZED
    )
# Create your views here.
