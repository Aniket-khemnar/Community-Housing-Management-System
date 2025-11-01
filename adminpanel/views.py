from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.utils import timezone

from users.models import CustomUser
from maintenance.models import MaintenancePayment
from visitors.models import Visitor
from complaints.models import Complaint
from notices.models import Notice
from .models import GuardTask
from complaints.models import Complaint
from maintenance.models import MaintenancePayment
from django.db.models import Q



def admin_login(request):
    if request.user.is_authenticated:
        if request.user.role == 'Admin':
            return redirect('admin_dashboard')
        elif request.user.role == 'Resident':
            return redirect('user_dashboard')
        elif request.user.role == 'Guard':
            return redirect('guard_dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None and user.role == 'Admin':
            login(request, user)
            return redirect('admin_dashboard')
        else:
            messages.error(request, "Invalid credentials or not authorized.")

    return render(request, 'adminpanel/admin_login.html')


@login_required
def admin_logout(request):
    logout(request)
    return redirect('admin_login')

# this is helper function
def redirect_by_role(user):
    if user.role == 'Admin':
        return redirect('admin_dashboard')
    elif user.role == 'Resident':
        return redirect('user_dashboard')
    elif user.role == 'Guard':
        return redirect('guard_dashboard')
    else:
        return redirect('admin_login')



# Dashboard
@login_required(login_url='login')
def admin_dashboard(request):

    if not request.user.is_authenticated or request.user.role != 'Admin':
        return redirect('login')

    residents = CustomUser.objects.filter(role='Resident')
    payments = MaintenancePayment.objects.all().order_by('-date_paid')
    visitors = Visitor.objects.all().order_by('-entry_time')
    complaints = Complaint.objects.all().order_by('-created_at')
    notices = Notice.objects.all().order_by('-date_posted') 
    context = {
        'residents': residents,
        'payments': payments,
        'visitors': visitors,
        'complaints': complaints,
        'notices': notices,
    }
    return render(request, 'adminpanel/admin_dashboard.html', context)


#Admin views
@login_required
def manage_users(request):
    if request.user.role != 'Admin':
        return redirect('login')
    users = CustomUser.objects.all()
    admins = CustomUser.objects.filter(role='Admin').count()  
    return render(request, 'adminpanel/manage_users.html', {'users': users, 'admins': admins})

@login_required
def admin_check(user):
    return user.is_authenticated and user.role == 'admin'

@login_required
def manage_payments(request):
    if request.user.role != 'Admin':
        return redirect('login')

    status_filter = request.GET.get('status', 'all')

    if status_filter == 'Paid':
        payments = MaintenancePayment.objects.filter(status='Paid')
    elif status_filter == 'Pending':
        payments = MaintenancePayment.objects.filter(status='Pending')
    else:
        payments = MaintenancePayment.objects.all()

    return render(request, 'adminpanel/manage_payments.html', {
        'payments': payments,
        'status_filter': status_filter,
    })


@login_required
def manage_complaints(request):
    if request.user.role != 'Admin':
        return redirect_by_role(request.user)
    complaints = Complaint.objects.all()
    return render(request, 'adminpanel/manage_complaints.html', {'complaints': complaints})



@login_required
def manage_visitors(request):
   
    role = request.GET.get('role')
    query = request.GET.get('q', '').strip()

    visitors = Visitor.objects.select_related('added_by', 'flat_number').all()
     #here it filter based on role
    if role == 'guard':
        visitors = visitors.filter(added_by__role__iexact='guard')
    elif role == 'resident':
        visitors = visitors.filter(added_by__role__iexact='resident')

    #here it search based on name and flat number
    if query:
        visitors = visitors.filter(
            Q(name__icontains=query) |
            Q(flat_number__flat_number__icontains=query)
        )

    context = {
        'visitors': visitors,
        'selected_role': role,
    }
    return render(request, 'adminpanel/manage_visitors.html', context)


#resident
def add_resident(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        flat_no = request.POST.get('flat_no') 

        
        user = CustomUser.objects.create_user(
            username=name,
            email=email,
            password=password,
            role='Resident',
            flat_number=flat_no,
            added_by=request.user 
            
        )

        messages.success(request, 'Resident added successfully!')
        return redirect('manage_users')

    return render(request, 'adminpanel/add_resident.html')



#Notice
@login_required
def add_notice(request):
    if request.user.role != 'Admin':
        return redirect_by_role(request.user)

    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        Notice.objects.create(title=title, description=description, created_at=timezone.now())
        messages.success(request, "Notice added successfully!")
        return redirect('admin_dashboard')

    return render(request, 'adminpanel/add_notice.html')



#visitors View for Admin
@login_required
def view_visitors(request):
    if request.user.role != 'Admin':
        return redirect_by_role(request.user)
    visitors = Visitor.objects.all().order_by('-entry_time')
    return render(request, 'adminpanel/view_visitors.html', {'visitors': visitors})


@login_required
def view_complaints(request):
    if request.user.role != 'Admin':
        return redirect_by_role(request.user)
    complaints = Complaint.objects.all().order_by('-created_at')
    return render(request, 'adminpanel/view_complaints.html', {'complaints': complaints})

def resolve_complaint(request, complaint_id):
    complaint = get_object_or_404(Complaint, id=complaint_id)
    complaint.status = "Resolved"
    complaint.save()
    messages.success(request, "Complaint marked as resolved successfully.")
    return redirect('manage_complaints')

@login_required
def view_payments(request):
    if request.user.role != 'Admin':
        return redirect_by_role(request.user)
    payments = MaintenancePayment.objects.all().order_by('-payment_date')
    return render(request, 'adminpanel/view_payments.html', {'payments': payments})

@login_required
def edit_user(request, user_id):
    user = get_object_or_404(CustomUser, id=user_id)
    
    if request.method == 'POST':
        user.username = request.POST.get('username')
        user.email = request.POST.get('email')
        user.is_admin = 'is_admin' in request.POST
        user.save()
        return redirect('manage_users')
    
    return render(request, 'adminpanel/edit_user.html', {'user': user})

@login_required
def delete_user(request, user_id):
    user = get_object_or_404(CustomUser, id=user_id)
    
    if request.method == 'POST':
        user.delete()
        messages.success(request, f"User '{user.username}' has been deleted.")
        return redirect('manage_users')

    return render(request, 'adminpanel/confirm_delete.html', {'user': user})    

def manage_guard_tasks(request):
    tasks = GuardTask.objects.all().order_by('-created_at')
    return render(request, 'adminpanel/manage_guard_tasks.html', {'tasks': tasks})

# Add new task
def add_guard_task(request):
    guards = CustomUser.objects.filter(role='guard')

    if request.method == 'POST':
        guard_id = request.POST.get('guard')
        title = request.POST.get('title')
        description = request.POST.get('description')
        due_date = request.POST.get('due_date')

        guard = get_object_or_404(CustomUser, id=guard_id)
        GuardTask.objects.create(
            guard=guard,
            title=title,
            description=description,
            due_date=due_date
        )
        messages.success(request, f"Task '{title}' assigned to {guard.username}.")
        return redirect('manage_guard_tasks')

    return render(request, 'adminpanel/add_guard_task.html', {'guards': guards})

# Mark task as completed
def complete_guard_task(request, task_id):
    task = get_object_or_404(GuardTask, id=task_id)
    task.is_completed = True
    task.save()
    messages.success(request, f"Task '{task.title}' marked as completed.")
    return redirect('manage_guard_tasks') 

@login_required
def make_admin(request, user_id):
    if request.user.role != 'Admin':
        return redirect('login')

    user = get_object_or_404(CustomUser, id=user_id)
    user.role = 'Admin'
    user.is_staff = True
    user.save()
    messages.success(request, f"{user.username} has been promoted to Admin.")
    return redirect('manage_users')


@login_required
def remove_admin(request, user_id):
    if request.user.role != 'Admin':
        return redirect('login')

    user = get_object_or_404(CustomUser, id=user_id)
    user.role = 'Resident'
    user.is_staff = False
    user.save()
    messages.success(request, f"{user.username} has been demoted to Resident.")
    return redirect('manage_users')       