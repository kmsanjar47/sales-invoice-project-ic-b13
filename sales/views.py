from django.shortcuts import get_object_or_404, render
from .models import Sale
from datetime import timedelta
# Create your views here.

def invoice(request, sale_id):
    sale = get_object_or_404(Sale, pk=sale_id)
    due_date = sale.sale_date.date() + timedelta(days=30)
    invoice_number = f"INV-{sale.sale_date.year}-{sale.id:05d}"
    
    context = {
        'sale': sale,
        'invoice_number': invoice_number,
        'invoice_date': sale.sale_date.date(),
        'due_date': due_date,
        'sale_items': sale.saleitems.all(),
        'total': sale.total_amount,
    }
    
    return render(request, 'invoice.html', context)   