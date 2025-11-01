from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django import forms
from .models import Visitor
from .forms import VisitorForm
from django.utils import timezone
from django.contrib import messages

@login_required
def my_visitors(request):
    visitors = request.user.visitors.all()
    return render(request, 'visitors/my_visitors.html', {'visitors': visitors})

@login_required(login_url='login')
def view_visitors(request):
    visitors = Visitor.objects.all().order_by('-entry_time')
    return render(request, 'visitors/view_visitors.html', {'visitors': visitors})

@login_required
def add_visitor(request):   #this function for Resident to add visitor
    if request.method == 'POST':
        form = VisitorForm(request.POST)
        if form.is_valid():
            visitor = form.save(commit=False)
            visitor.flat_number = request.user 
            visitor.added_by = request.user
            visitor.save()
            return redirect('my_visitors')
    else:
        form = VisitorForm(initial={'flat_number': request.user.id})
    return render(request, 'visitors/add_visitor.html', {'form': form})


@login_required
def edit_visitor(request, pk):
    visitor = get_object_or_404(Visitor, pk=pk, flat_number=request.user)
    
    if request.method == 'POST':
        form = VisitorForm(request.POST, instance=visitor)
        if form.is_valid():
            visitor = form.save(commit=False)
            visitor.flat_number = request.user  
            visitor.save()
            return redirect('my_visitors')
    else:
        form = VisitorForm(instance=visitor)
    
    return render(request, 'visitors/edit_visitor.html', {'form': form, 'visitor': visitor})

@login_required
def delete_visitor(request, pk):
    visitor = get_object_or_404(Visitor, pk=pk, flat_number=request.user)
    
    if request.method == 'POST':
        visitor.delete()
        messages.success(request, f"Visitor '{visitor.name}' deleted successfully.")
        return redirect('my_visitors')
    
    return render(request, 'visitors/confirm_delete.html', {'visitor': visitor})

@login_required(login_url='login')
def mark_exit(request, visitor_id):
    visitor = get_object_or_404(Visitor, id=visitor_id)

    if visitor.exit_time:
        messages.warning(request, f"{visitor.name} has already exited.")
    else:
        visitor.exit_time = timezone.now()
        visitor.save()
        messages.success(request, f"✅ Exit marked for {visitor.name} at {visitor.exit_time.strftime('%H:%M %p')}")

    return redirect('view_visitors')    