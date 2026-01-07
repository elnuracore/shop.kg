# products/views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import models  # Добавьте эту строку
from .models import Product, Review
from .forms import ReviewForm

def product_list(request):
    products = Product.objects.all()
    return render(
        request,
        'product/products_list.html',
        {'products': products}
    )

def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    reviews = product.reviews.all().order_by('-created_at')
    
    if request.method == 'POST':
        if not request.user.is_authenticated:
            messages.error(request, 'Войдите в систему, чтобы оставить отзыв.')
            return redirect('login')
        
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.product = product
            review.user = request.user
            review.save()
            messages.success(request, 'Ваш отзыв добавлен!')
            return redirect('product_detail', id=product.id)
    else:
        form = ReviewForm()
    
    # Используем models.Avg
    average_rating = product.reviews.aggregate(models.Avg('rating'))['rating__avg'] or 0
    
    return render(
        request,
        'product/products_detail.html',
        {
            'product': product,
            'reviews': reviews,
            'form': form,
            'average_rating': average_rating
        }
    )

@login_required
def delete_review(request, review_id):
    review = get_object_or_404(Review, id=review_id)
    
    if review.user == request.user or request.user.is_staff:
        product_id = review.product.id
        review.delete()
        messages.success(request, 'Отзыв удален.')
    else:
        messages.error(request, 'У вас нет прав для удаления этого отзыва.')
    
    return redirect('product_detail', id=product_id)