from django.shortcuts import render, redirect, get_object_or_404
from .models import Battery, Transaction
from .forms import BatteryForm, TransactionForm
from django.http import HttpResponse
from reportlab.pdfgen import canvas
import csv

def battery_list(request):
    batteries = Battery.objects.all()

    # Adjust the filters to match the exact condition values you use
    good_condition_count = batteries.filter(condition__iexact='good').count()
    needs_replacement_count = batteries.filter(condition__iexact='needs replacement').count()

    return render(request, 'inventory/battery_list.html', {
        'batteries': batteries,
        'good_condition_count': good_condition_count,
        'needs_replacement_count': needs_replacement_count,
    })


def battery_form(request, id=None):
    battery = get_object_or_404(Battery, id=id) if id else None
    if request.method == "POST":
        form = BatteryForm(request.POST, instance=battery)
        if form.is_valid():
            form.save()
            return redirect('battery_list')
    else:
        form = BatteryForm(instance=battery)
    return render(request, 'inventory/battery_form.html', {'form': form})

def transaction_list(request):
    transactions = Transaction.objects.all()
    return render(request, 'inventory/transaction_list.html', {'transactions': transactions})

def add_transaction(request):
    if request.method == "POST":
        form = TransactionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('transaction_list')
    else:
        form = TransactionForm()
    return render(request, 'inventory/transaction_form.html', {'form': form})

# CSV report
def report_csv(request):
    batteries = Battery.objects.all()
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="batteries.csv"'
    writer = csv.writer(response)
    writer.writerow(['Battery ID', 'Charge Status', 'Condition'])
    for b in batteries:
        writer.writerow([b.battery_id, b.charge_status, b.condition])
    return response

# PDF report
def report_pdf(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="batteries.pdf"'
    p = canvas.Canvas(response)
    y = 800
    for b in Battery.objects.all():
        p.drawString(100, y, f"{b.battery_id} | {b.charge_status} | {b.condition}")
        y -= 20
    p.showPage()
    p.save()
    return response
