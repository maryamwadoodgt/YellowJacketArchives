from django.shortcuts import render
from django.shortcuts import get_object_or_404, redirect
from movies.models import Movie
from .utils import calculate_total_items
from .models import Order, Item
from django.db.models import Sum
from decimal import Decimal
from django.contrib.auth.decorators import login_required
from django.utils.translation import gettext as _


def index(request):
    cart_total = 0
    movies_in_cart = []
    cart = request.session.get('cart', {})
    movie_ids = list(cart.keys())
    if (movie_ids != []):
        movies_in_cart = Movie.objects.filter(id__in=movie_ids)
        cart_total = calculate_total_items(cart, movies_in_cart)

    template_data = {
        'title': _('Borrow Cart'),
        'movies_in_cart': movies_in_cart,
        'cart_total': cart_total,
    }
    return render(request, 'cart/index.html', {'template_data': template_data})

def add(request, id):
    get_object_or_404(Movie, id=id)
    cart = request.session.get('cart', {})
    cart[id] = request.POST['quantity']
    request.session['cart'] = cart
    return redirect('cart.index')

def clear(request):
    request.session['cart'] = {}
    return redirect('cart.index')

@login_required
def purchase(request):
    cart = request.session.get('cart', {})
    movie_ids = list(cart.keys())

    if (movie_ids == []):
        return redirect('cart.index')
    
    movies_in_cart = Movie.objects.filter(id__in=movie_ids)
    total_items = calculate_total_items(cart, movies_in_cart)

    order = Order()
    order.user = request.user
    order.total_items = total_items
    order.save()

    for movie in movies_in_cart:
        item = Item()
        item.movie = movie
        item.order = order
        item.quantity = cart[str(movie.id)]
        item.save()

        # Decrement stock count for the movie
        stock = movie.stocks.filter(branch__isnull=False).first()
        if stock:
            stock.count = max(stock.count - int(item.quantity), 0)
            stock.save()

    request.session['cart'] = {}
    template_data = {}
    template_data['title'] = 'Purchase confirmation'
    template_data['order_id'] = order.id
    return render(request, 'cart/purchase.html', {'template_data': template_data})