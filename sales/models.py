from django.utils import timezone

from django.db import models

# Create your models here.
# Customer, Product, Sale, SaleItem


class Customer(models.Model):
    name = models.CharField(max_length=255, help_text="Customer's full name")
    email = models.EmailField(unique=True, help_text="Customer's email address")
    phone = models.CharField(max_length=20, help_text="Customer's phone number")
    address = models.TextField(help_text="Customer's address")
    city = models.CharField(max_length=100, blank=True)
    state = models.CharField(max_length=100, blank=True)
    postal_code = models.CharField(max_length=20, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ["name"]
        verbose_name_plural = "Customers"

    def __str__(self):
        return self.name
    

class Product(models.Model):
    name = models.CharField(max_length=255, help_text="Product name")
    description = models.TextField(blank=True, help_text="Product description")
    sku = models.CharField(max_length=100, unique=True, help_text="Stock Keeping Unit")
    price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Product Price")
    category = models.CharField(max_length=50,default="other",help_text="Product Category")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "Products"
        
    def __str__(self):
        return f"{self.name} (${self.price})"
    


class Sale(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.PROTECT)  
    sale_date = models.DateTimeField(default=timezone.now)
    total_amount = models.DecimalField(max_digits=12,decimal_places=2, default=0)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-sale_date"]
        verbose_name_plural = "Sales"

    def __str__(self):
        return f"Sale #{self.id} - {self.customer.name} - ${self.total_amount}"
    
    def save(self, *args, **kwargs):
        if self.pk:
            self.calculate_total()
        super().save(*args, **kwargs)
    
    def calculate_total(self):
        """Calculate total from sale items"""
        if self.pk:  # Only calculate if the sale has been saved to DB
            # total = sum(
            #     item.quantity * item.unit_price
            #     for item in self.saleitems.all()
            # )

            total = 0
            for item in self.saleitems.all():
                if item.quantity and item.unit_price:
                    total += item.quantity * item.unit_price

            self.total_amount = total
        return self.total_amount
    

class SaleItem(models.Model):
    sale = models.ForeignKey(Sale, on_delete=models.CASCADE, related_name='saleitems')
    product = models.ForeignKey(Product,on_delete=models.PROTECT)
    quantity = models.PositiveBigIntegerField(help_text="Quantities Sold")
    unit_price = models.DecimalField(max_digits=10, decimal_places=2, help_text="price per unit")

    class Meta:
        verbose_name_plural = "Sale Items"
        
    def __str__(self):
        return f"{self.product.name} x {self.quantity} (Sale #{self.sale.id})"
    
    @property
    def line_total(self):
        if self.quantity and self.unit_price :
            return self.quantity * self.unit_price
    

    
