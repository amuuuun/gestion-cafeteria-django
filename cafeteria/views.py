from decimal import Decimal

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Value, DecimalField, IntegerField, F
from django.db.models.functions import Coalesce

from menu.models import Product
from orders.models import Order


def home(request):
    return render(request, 'home.html')


@login_required
def dashboard_view(request):
    total_revenue = Order.objects.filter(status='paid').aggregate(
        total=Coalesce(
            Sum('total_amount'),
            Value(Decimal('0.00')),
            output_field=DecimalField(max_digits=10, decimal_places=2)
        )
    )['total']

    total_orders = Order.objects.count()
    total_products = Product.objects.count()
    low_stock = Product.objects.filter(stock__lte=F('low_stock_limit')).count()

    popular_products = Product.objects.annotate(
        total_sold=Coalesce(
            Sum('order_items__quantity'),
            Value(0),
            output_field=IntegerField()
        )
    ).filter(total_sold__gt=0).order_by('-total_sold')[:5]

    low_stock_products = Product.objects.select_related('category').filter(
        stock__lte=F('low_stock_limit')
    ).order_by('stock')[:6]

    recent_orders = Order.objects.select_related('user').order_by('-created_at')[:5]

    context = {
        'stats': {
            'total_revenue': total_revenue,
            'total_orders': total_orders,
            'total_products': total_products,
            'low_stock': low_stock,
        },
        'popular_products': popular_products,
        'low_stock_products': low_stock_products,
        'recent_orders': recent_orders,
    }
    return render(request, 'dashboard.html', context)
