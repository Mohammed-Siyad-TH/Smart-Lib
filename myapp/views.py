from django.shortcuts import render,redirect
from .models import*
from django .contrib import messages
from .forms import Createuserform
from django.db.models import Q

# Create your views here.

def base (request):
    query = request.GET.get('q', '')
    products = Product.objects.all()
    if query:
        products = Product.objects.filter(
            Q(product_name__icontains=query) |
            Q(product_description__icontains=query)
        )
    cart_count = 0
    if request.user.is_authenticated:
        cart, created = Cart.objects.get_or_create(
            user=request.user
        )
        cart_count = CartItem.objects.filter(
            cart=cart
        ).count()
    dict_products = {
        'data': products,
        'cart_count': cart_count,
        'query': query
    }
    return render(request,'base.html',dict_products)

def home(request):
    cart_count = 0
    if request.user.is_authenticated:
        cart, created = Cart.objects.get_or_create(
            user=request.user
         )
        cart_count = CartItem.objects.filter(
            cart=cart
         ).count()
    
    new_arrivals=Product.objects.all().order_by('-id')[:4]
    data={
        'new_arrivals':new_arrivals,
        'accessories': accessories,
        'cart_count': cart_count
    }
    return render(request,'home.html',data)



def signup(request):
    if request.method=='POST':
        form=Createuserform(request.POST)
        if form.is_valid():
            form.save()
            username=form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}!')
            return redirect('login')
    else:
        form=Createuserform()
    return render(request,'signup.html',{'form':form })


from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm

def login_view(request):
    if request.method=='POST':
        form=AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request,user)
                return redirect(home)
    else:
        form = AuthenticationForm()
    return render(request,'login.html',{'form':form })



from django.contrib.auth import logout

def logout_view(request):
    logout(request)
    return redirect('login')


from django.contrib.auth.decorators import login_required

@login_required
def profile(request):
    ob, created = Profile.objects.get_or_create(user=request.user)
    return render (request, 'profile.html',{'data':ob})

@login_required
def edit_profile(request):
    ob, created=Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        ob.bio=request.POST.get('bio')
        ob.location=request.POST.get('location')
        ob.birth_date=request.POST.get('date')
        ob.profile_image=request.FILES.get('image')

        ob.save()
        return redirect('profile')
    return render(request, 'edit_profile.html',{'data': ob })





from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required

@login_required
def cart(request,id):
    product = get_object_or_404(Product,id=id)
    cart, created = Cart.objects.get_or_create(
        user=request.user
    )
    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product
    )
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    messages.success(request, "Product added to cart successfully!")
    # return redirect('products')
    return redirect(request.META.get('HTTP_REFERER', 'products'))

 

@login_required
def checkout(request):
    cart, created = Cart.objects.get_or_create(
        user=request.user
    )
    items = CartItem.objects.filter(cart=cart)
    item_count = items.count()
    total = 0
    for item in items:
        print("BEFORE:", item.product.product_price)
        price = item.product.product_price.replace(',', '')
        print("AFTER:", price)
        total += int(price) * item.quantity

    data = {
        'items': items,
        'total': total,
        'item_count': item_count
    }
    return render(request,'checkout.html',data)


@login_required
def delete_cart_item(request,id):
    item = CartItem.objects.get(id=id)
    item.delete()
    return redirect('checkout')

@login_required
def increase_quantity(request,id):
    item = CartItem.objects.get(id=id)
    item.quantity += 1
    item.save()
    return redirect('checkout')

@login_required
def decrease_quantity(request,id):
    item = CartItem.objects.get(id=id)
    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()
    return redirect('checkout')



@login_required
def place_order(request):
    cart, created = Cart.objects.get_or_create(
        user=request.user
    )
    items = CartItem.objects.filter(cart=cart)
    total = 0
    for item in items:
        price = item.product.product_price.replace(',', '')
        total += int(price) * item.quantity
    order = Order.objects.create(
        user=request.user,
        total_price=total
    )
    for item in items:
        OrderItem.objects.create(
            order=order,
            product=item.product,
            quantity=item.quantity
        )
    items.delete()
    return redirect('purchase_done')

@login_required
def my_orders(request):
    orders = Order.objects.filter( user=request.user).order_by('-id')
    return render(request,'my_orders.html',{'orders': orders}
    )


@login_required
def delete_order(request, id):
    order = Order.objects.get(id=id)
    order.delete()
    # messages.success(request, "Order deleted successfully.")
    return redirect('my_orders')


def product_detail(request, id):
    product = Product.objects.get(id=id)
    data = {
        'product': product
    }
    return render(request,'product_detail.html',data)


@login_required
def checkout_details(request):
    if request.method == "POST":
        fn = request.POST.get('name')
        ph = request.POST.get('phone')
        ad = request.POST.get('address')
        ct = request.POST.get('city')
        pc = request.POST.get('pincode')
        pmnt = request.POST.get('payment')

        ob = Buy(
            user=request.user,
            full_name=fn,
            phone=ph,
            address=ad,
            city=ct,
            pincode=pc,
            payment_method=pmnt
        )
        ob.save()
        return redirect('place_order')
    return render(request,'checkout_details.html')


def purchase_done(request):
    return render(request,'purchase_done.html')




from django.shortcuts import get_object_or_404, redirect
from .models import Product, Wishlist, WishlistItem
from django.contrib.auth.decorators import login_required

@login_required
def add_to_wishlist(request, id):
    product = get_object_or_404(Product, id=id)
    wishlist, created = Wishlist.objects.get_or_create(
        user=request.user
    )
    WishlistItem.objects.get_or_create(
        wishlist=wishlist,
        product=product
    )
    messages.success(request, f"{product.product_name} added to your wishlist ❤️")
    return redirect(request.META.get('HTTP_REFERER', 'products'))

@login_required
def wish_list(request):
    wishlist, created = Wishlist.objects.get_or_create(
        user=request.user
    )
    items = WishlistItem.objects.filter(
        wishlist=wishlist
    )
    return render(request, 'wishlist.html', {
        'items': items
    })


@login_required
def remove_wishlist(request, id):
    item = get_object_or_404(
        WishlistItem,
        id=id,
        wishlist__user=request.user
    )
    item.delete()
    return redirect('wish_list')

@login_required
def search(request):
    query = request.GET.get('q')
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart_count = CartItem.objects.filter(cart=cart).count()
    results = Product.objects.all()
    if query:
        results = results.filter(product_name__icontains=query)
    context = {
        "data": results,
        "query": query,
        "cart_count": cart_count,
    }

    return render(request, "search.html", context)


def products(request):
    data = Product.objects.filter(category_name_id=1)

    cart_count = 0
    query = request.GET.get('q')
    if request.user.is_authenticated:
        cart, created = Cart.objects.get_or_create( user=request.user )
        cart_count = CartItem.objects.filter(cart=cart).count()      
        
        data=Product.objects.filter(category_name_id=1)
    if query:
        data = data.filter(product_name__icontains=query)  
    dict_products={
        'data':data,
        'cart_count':cart_count,
        "query": query
    }
    return render(request,'products.html',dict_products)


@login_required
def accessories(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart_count = CartItem.objects.filter(cart=cart).count()
    query = request.GET.get('q')
    data = Product.objects.filter(category_name=2)
    if query:
        data = data.filter(product_name__icontains=query)
    context = {
        'data': data,
        'cart_count': cart_count,
        'query': query,
    }
    return render(request, 'accessories.html', context)