from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models.deletion import ProtectedError

from .models import Product, Category
from .forms import ProductForm, CategoryForm


@login_required
def product_list(request):
    products = Product.objects.select_related('category').all()
    categories = Category.objects.all()
    selected_category = request.GET.get('category', '')
    search = request.GET.get('search', '')

    if selected_category:
        products = products.filter(category_id=selected_category)

    if search:
        products = products.filter(name__icontains=search)

    context = {
        'products': products,
        'categories': categories,
        'selected_category': selected_category,
        'search': search,
    }
    return render(request, 'menu/product_list.html', context)


@login_required
def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Produit ajouté avec succès.')
            return redirect('product_list')
        messages.error(request, 'Veuillez corriger les erreurs.')
    else:
        form = ProductForm()

    return render(request, 'menu/product_form.html', {
        'form': form,
        'title': 'Ajouter un produit',
        'button_text': 'Ajouter'
    })


@login_required
def product_update(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, 'Produit modifié avec succès.')
            return redirect('product_list')
        messages.error(request, 'Veuillez corriger les erreurs.')
    else:
        form = ProductForm(instance=product)

    return render(request, 'menu/product_form.html', {
        'form': form,
        'title': 'Modifier le produit',
        'button_text': 'Modifier'
    })


@login_required
def product_delete(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == 'POST':
        try:
            product.delete()
            messages.success(request, 'Produit supprimé avec succès.')
        except ProtectedError:
            messages.error(request, 'Impossible de supprimer ce produit car il existe dans des commandes.')
        return redirect('product_list')

    return render(request, 'menu/product_confirm_delete.html', {'product': product})


@login_required
def category_list(request):
    categories = Category.objects.prefetch_related('products').all()
    return render(request, 'menu/category_list.html', {'categories': categories})


@login_required
def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Catégorie ajoutée avec succès.')
            return redirect('category_list')
        messages.error(request, 'Veuillez corriger les erreurs.')
    else:
        form = CategoryForm()

    return render(request, 'menu/category_form.html', {
        'form': form,
        'title': 'Ajouter une catégorie',
        'button_text': 'Ajouter'
    })


@login_required
def category_update(request, category_id):
    category = get_object_or_404(Category, id=category_id)

    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, 'Catégorie modifiée avec succès.')
            return redirect('category_list')
        messages.error(request, 'Veuillez corriger les erreurs.')
    else:
        form = CategoryForm(instance=category)

    return render(request, 'menu/category_form.html', {
        'form': form,
        'title': 'Modifier la catégorie',
        'button_text': 'Modifier'
    })


@login_required
def category_delete(request, category_id):
    category = get_object_or_404(Category, id=category_id)

    if request.method == 'POST':
        try:
            category.delete()
            messages.success(request, 'Catégorie supprimée avec succès.')
        except ProtectedError:
            messages.error(request, 'Impossible de supprimer cette catégorie car un de ses produits existe dans des commandes.')
        return redirect('category_list')

    return render(request, 'menu/category_confirm_delete.html', {'category': category})
