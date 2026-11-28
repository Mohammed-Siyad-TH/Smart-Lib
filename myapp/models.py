from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    category_name= models.CharField(max_length=40, null=True)
    def __str__(self):
        return self.category_name
    
class Product(models.Model):

    product_image=models.ImageField(upload_to='product_image')
    product_name=models.CharField(max_length=20)
    product_description=models.CharField(max_length=50)
    product_details=models.TextField(blank=True,null=True)
    product_originalprice=models.CharField(max_length=10,default='0')
    product_price=models.CharField(max_length=10)
    category_name = models.ForeignKey(Category,on_delete=models.CASCADE)

    def __str__(self):
        return self.product_name



class Profile(models.Model):
    user=models.OneToOneField(User, on_delete=models.CASCADE)
    bio=models.TextField(max_length=500, blank=True)
    location=models.CharField(max_length=30)
    birth_date=models.DateField(null=True,blank=True)
    profile_image=models.ImageField(upload_to='profile_images/',null=True, blank=True)
    

    def __str__(self):
        return self.user.username



    
    
class Cart(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    def __str__(self):
        return self.user.username
    
class CartItem(models.Model):
    cart = models.ForeignKey(Cart,on_delete=models.CASCADE)
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    def __str__(self):
        return self.product.product_name
    
class Order(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    total_price = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"Order {self.id} by {self.user.username}"
    
class OrderItem(models.Model):
    order = models.ForeignKey(Order,on_delete=models.CASCADE)
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    def __str__(self):
        return self.product.product_name

class Buy(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    full_name=models.CharField(max_length=100)
    phone=models.CharField(max_length=15)
    address=models.TextField()
    city = models.CharField(default=None,max_length=50)
    pincode = models.CharField(default=None,max_length=10)
    payment_method=models.CharField(max_length=20)
    # total=models.CharField(max_length=20)
    ordered_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name



class Wishlist(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    def __str__(self):
        return self.user.username


class WishlistItem(models.Model):
    wishlist = models.ForeignKey(Wishlist, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('wishlist', 'product')