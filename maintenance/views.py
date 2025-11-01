from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required,user_passes_test
from django.contrib import messages 
from .models import MaintenancePayment
from .forms import MaintenancePaymentForm,MAINTENANCE_RATES
from users.models import CustomUser 


def admin_required(user):
    return user.is_authenticated and user.role == 'Admin'

@login_required
def payment_list(request):
    payments = MaintenancePayment.objects.all()
    return render(request, 'maintenance/payment_list.html', {'payments': payments})

#here list out payment for login users
@login_required
def my_payments(request):
    payments = MaintenancePayment.objects.filter(user=request.user)
    return render(request, 'maintenance/my_payments.html', {'payments': payments})


@login_required
def add_payment(request):
    if request.method == 'POST':
        form = MaintenancePaymentForm(request.POST, user=request.user)
        if form.is_valid():
            payment = form.save(commit=False)
            payment.user = request.user  
            payment.amount = MAINTENANCE_RATES.get(payment.flat_type, 0)
            payment.save()
            return redirect('my_payments')
    else:
        form = MaintenancePaymentForm(user=request.user)

    return render(request, 'maintenance/add_payment.html', {'form': form})


@login_required
def edit_payment(request, payment_id):
    payment = get_object_or_404(MaintenancePayment, id=payment_id, user=request.user)

    if request.method == 'POST':
        form = MaintenancePaymentForm(request.POST, instance=payment, user=request.user)
        if form.is_valid():
            updated_payment = form.save(commit=False)
            updated_payment.user = request.user
            updated_payment.amount = MAINTENANCE_RATES.get(updated_payment.flat_type, 0)
            updated_payment.save()
            return redirect('my_payments')
    else:
        form = MaintenancePaymentForm(instance=payment, user=request.user)

    return render(request, 'maintenance/edit_payment.html', {'form': form, 'payment': payment})


@login_required
def delete_payment(request, pk):
    payment = get_object_or_404(MaintenancePayment, pk=pk)
    if request.method == 'POST':
        payment.delete()
        return redirect('payment_list')
    return render(request, 'maintenance/delete_payment.html', {'payment': payment})
