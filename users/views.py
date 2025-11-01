from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .forms import CustomUserCreationForm
from .models import CustomUser
from maintenance.models import MaintenancePayment
from complaints.models import Complaint
from visitors.models import Visitor
from adminpanel.models import GuardTask
from notices.models import Notice
from .forms import ProfileForm


def home(request):
    return render(request, 'users/home.html')


def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully! Please log in.")
            return redirect('login')
    else:
        form = CustomUserCreationForm()

    return render(request, 'users/register.html', {'form': form})


def login_view(request):
    error = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            if user.role == 'Admin':
                return redirect('admin_dashboard')
            elif user.role == 'Resident':
                return redirect('user_dashboard')
            elif user.role == 'Guard':
                return redirect('guard_dashboard')
            else:
                error = "Invalid role assigned to this account."
        else:
            error = "Invalid username or password."

    return render(request, 'users/login.html', {'error': error})


@login_required
def logout_view(request):
    logout(request)
    messages.success(request, "Logged out successfully.")
    return redirect('login')

#user views
@login_required
def user_dashboard(request):
    if request.user.role != 'Resident':
        return redirect('login')

    notices = Notice.objects.all().order_by('-created_at')
    return render(request, 'users/user_dashboard.html', {'notices': notices})

@login_required
def manage_profile(request):
    user = request.user

    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully!")
            return redirect('user_dashboard')
    else:
        form = ProfileForm(instance=user)

    return render(request, 'users/manage_profile.html', {'form': form})

@login_required
def my_payments(request):
    if request.user.role != 'Resident':
        return redirect('login')

    payments = request.user.maintenancepayment_set.all()
    return render(request, 'users/my_payments.html', {'payments': payments})


@login_required
def submit_complaint(request):
    if request.user.role != 'Resident':
        return redirect('login')

    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')

        Complaint.objects.create(
            user=request.user,
            title=title,
            description=description,
            status='Pending'
        )
        messages.success(request, 'Complaint submitted successfully.')
        return redirect('user_dashboard')

    return render(request, 'users/submit_complaint.html')


@login_required
def user_notices(request):
    if request.user.role != 'Resident':
        return redirect('login')

    notices = Notice.objects.all().order_by('-created_at')
    return render(request, 'users/user_notices.html', {'notices': notices})

#Guard view
@login_required
def guard_dashboard(request):
    if request.user.role != 'Guard':
        return redirect('login')

    tasks = GuardTask.objects.filter(guard=request.user).order_by('-created_at')
    return render(request, 'users/guard_dashboard.html', {'tasks': tasks})


@login_required
def guard_visitors(request):
    if request.user.role != 'Guard':
        return redirect('login')

    residents = CustomUser.objects.filter(role='Resident')
    visitors = Visitor.objects.all().order_by('-entry_time')

    if request.method == 'POST':
        name = request.POST.get('name')
        flat_id = request.POST.get('flat_number')
        purpose = request.POST.get('purpose')

        try:
            flat_user = CustomUser.objects.get(id=flat_id)
            Visitor.objects.create(
                name=name,
                flat_number=flat_user,
                purpose=purpose
            )
            messages.success(request, f'Visitor "{name}" added successfully!')
        except CustomUser.DoesNotExist:
            messages.error(request, "Invalid flat number selected.")

        return redirect('guard_visitors')

    return render(request, 'users/guard_visitors.html', {
        'visitors': visitors,
        'residents': residents
    })


@login_required
def mark_exit(request, visitor_id):
    if request.method == 'POST':
        visitor = get_object_or_404(Visitor, id=visitor_id)
        visitor.exit_time = timezone.now()
        visitor.save()
        messages.success(request, f"Exit marked for visitor '{visitor.name}'.")

    return redirect('guard_visitors')


@login_required
def guard_tasks(request):
    if request.user.role != 'Guard':
        return redirect('login')

    tasks = GuardTask.objects.filter(guard=request.user).order_by('-created_at')
    return render(request, 'users/guard_tasks.html', {'tasks': tasks})


@login_required
def mark_task_complete(request, task_id):
    if request.user.role != 'Guard':
        return redirect('login')

    task = get_object_or_404(GuardTask, id=task_id, guard=request.user)
    task.is_completed = True
    task.save()
    messages.success(request, f"✅ Task '{task.title}' marked as completed.")
    return redirect('guard_tasks')

from django.contrib.auth.decorators import login_required

@login_required(login_url='login')
def add_visitor(request):  #this function is for Guard
    if request.method == 'POST':
        name = request.POST.get('name')
        flat_number_id = request.POST.get('flat_number')
        purpose = request.POST.get('purpose')

        if name and flat_number_id and purpose:
            try:
                flat_number = CustomUser.objects.get(id=flat_number_id)
                visitor = Visitor.objects.create(
                    name=name,
                    flat_number=flat_number,
                    purpose=purpose,
                    added_by=request.user 
                )

                messages.success(request, f"Visitor '{name}' added successfully!")
            except CustomUser.DoesNotExist:
                messages.error(request, "Invalid flat selected.")
        else:
            messages.error(request, "All fields are required.")

    return redirect('guard_visitors')
