from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction

from menu.models import Product, Category
from .models import Order, OrderItem
from .forms import OrderInfoForm


@login_required
def order_create(request):
    products = Product.objects.select_related('category').filter(is_available=True).order_by('category__name', 'name')
    categories = Category.objects.all()

    if request.method == 'POST':
        form = OrderInfoForm(request.POST)

        if form.is_valid():
            selected_items = []
            has_error = False

            for product in products:
                raw_quantity = request.POST.get(f'quantity_{product.id}', '0')

                try:
                    quantity = int(raw_quantity)
                except ValueError:
                    quantity = 0

                if quantity < 0:
                    messages.error(request, f'Quantité invalide pour {product.name}.')
                    has_error = True
                    continue

                if quantity > 0:
                    if quantity > product.stock:
                        messages.error(request, f'Stock insuffisant pour {product.name}. Stock disponible : {product.stock}.')
                        has_error = True
                    else:
                        selected_items.append((product, quantity))

            if not selected_items:
                messages.error(request, 'Choisis au moins un produit avec une quantité supérieure à 0.')
                has_error = True

            if not has_error:
                with transaction.atomic():
                    order = form.save(commit=False)
                    order.user = request.user
                    order.save()

                    for product, quantity in selected_items:
                        OrderItem.objects.create(
                            order=order,
                            product=product,
                            quantity=quantity,
                            price=product.price,
                            subtotal=product.price * quantity,
                        )
                        product.stock -= quantity
                        if product.stock == 0:
                            product.is_available = False
                        product.save(update_fields=['stock', 'is_available'])

                    order.calculate_total()

                messages.success(request, f'Commande #{order.id} créée avec succès.')
                return redirect('order_detail', order_id=order.id)
        else:
            messages.error(request, 'Veuillez corriger les informations de la commande.')
    else:
        form = OrderInfoForm(initial={'status': 'paid'})

    return render(request, 'orders/order_create.html', {
        'form': form,
        'products': products,
        'categories': categories,
    })


@login_required
def order_list(request):
    orders = Order.objects.select_related('user').prefetch_related('items').all()
    status = request.GET.get('status', '')

    if status:
        orders = orders.filter(status=status)

    return render(request, 'orders/order_list.html', {
        'orders': orders,
        'status': status,
    })


@login_required
def order_detail(request, order_id):
    order = get_object_or_404(
        Order.objects.select_related('user').prefetch_related('items__product'),
        id=order_id
    )
    return render(request, 'orders/order_detail.html', {'order': order})


@login_required
def order_delete(request, order_id):
    order = get_object_or_404(Order.objects.prefetch_related('items__product'), id=order_id)

    if request.method == 'POST':
        with transaction.atomic():
            for item in order.items.all():
                product = item.product
                product.stock += item.quantity
                product.is_available = True
                product.save(update_fields=['stock', 'is_available'])
            order.delete()

        messages.success(request, 'Commande supprimée et stock restauré.')
        return redirect('order_list')

    return render(request, 'orders/order_confirm_delete.html', {'order': order})
