from django.contrib import admin
from .models import Customer, Product, Sale, SaleItem
from django.urls import reverse
from django.utils.html import format_html
# Register your models here.

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'city', 'created_at']
    search_fields = ['name', 'email', 'phone']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Personal Info', {'fields' : ('name', 'email', 'phone')}),
        ('Address', {'fields' : ('address', 'city', 'state', 'postal_code')}),
        ('Timestamps', {'fields' : ('created_at', 'updated_at'), 'classes': ['collapse']}),
    )



@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'sku', 'category','price_display','created_at']
    search_fields = ['name', 'sku', 'category']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Product Details', {
            'fields': ('name', 'sku', 'category', 'price')
        }),
        ('Description', {
            'fields': ('description',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    @admin.display(description='Price')
    def price_display(self, obj):
        return f'${obj.price}'
    
    # price_display.short_description = 'Price'


class SaleItemInline(admin.TabularInline):
    model = SaleItem
    fields = ['product', 'quantity', 'unit_price', 'line_total']
    extra=1
    readonly_fields = ['line_total']

    def line_total(self, obj):
        return f"${obj.line_total}"


@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ['id', 'customer', 'sale_date','total_display', 'created_at', 'invoice_link']
    search_fields = ['customer__name', 'id']
    readonly_fields = ['created_at', 'updated_at', 'total_amount']
    inlines = [SaleItemInline]
    fieldsets = (
        ('Sale Information', {
            'fields': ('customer', 'sale_date', 'total_amount')
        }),
        ('Notes', {
            'fields': ('notes',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def save_formset(self, request, form, formset, change):
        super().save_formset(request, form, formset, change)
        form.instance.save()

    def invoice_link(self,obj):
        url = reverse("sales:invoice", args=[obj.id])
        return format_html(
            '<a class="button" href="{}" target="_blank">Inv</a>',
            url
        )
    invoice_link.short_description = "invoice"

    def total_display(self, obj):
        return f"${obj.total_amount}"
    
    total_display.short_description = 'Total Amount'