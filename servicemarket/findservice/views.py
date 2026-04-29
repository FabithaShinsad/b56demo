from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.models import User
from .forms import *
from django.contrib import messages
from .models import *
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required

@login_required
def dashboard_router(request):
    user = request.user
    if user.is_superuser or user.user_type == 'ADMIN':
        return redirect('admin_dashboard') # Replace with your actual URL name
    elif user.user_type == 'TECHNICIAN':
        return redirect('technician_dashboard')
    elif user.user_type == 'CLIENT':
        return redirect('customer_dashboard')
    else:
        return redirect('home')
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Booking

@login_required
def customer_dashboard(request):
    # Ensure only Clients see this dashboard
    if request.user.user_type != 'CLIENT':
        return render(request, 'error.html', {'message': 'Access Denied'})

    # Fetch all bookings for this specific customer
    user_bookings = Booking.objects.filter(customer=request.user).order_by('-date_booked')

    # Calculate statistics for the dashboard cards
    context = {
        'total_bookings': user_bookings.count(),
        'active_bookings': user_bookings.filter(status__in=['PENDING', 'APPROVED']).count(),
        'completed_bookings': user_bookings.filter(status='COMPLETED').count(),
        'recent_bookings': user_bookings[:5], # Get only the 5 most recent
    }

    return render(request, 'customer_dashboard.html', context)
    
@login_required
def technician_dashboard(request):
    if request.user.user_type != 'TECHNICIAN':
        return redirect('home') # Or show an "Access Denied" page
    return render(request, 'technician_dashboard.html')


@login_required
def admin_dashboard(request):
    if not request.user.is_staff and request.user.user_type != 'ADMIN':
        return redirect('home')

    context = {
        'total_users': User.objects.count(),
        'revenue': 1250, # Example placeholder
        'pending_techs': User.objects.filter(user_type='TECHNICIAN', is_active=False).count(),
        'categories': Category.objects.all(),
    }
    return render(request, 'admin_dashboard.html', context)

def homepage(request):
    cat = Category.objects.all()
    return render(request,'home.html',{'cat':cat})
def loginpage(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        print(username,password)
        user = authenticate(request,username = username, password = password)
        if user:
            login(request,user)
            messages.success(request,'user logged in')
            return redirect(homepage)
        else:
            messages.error(request,'No such user')    
    return render(request,'login.html')
def register(request):
    if request.method =='POST':
        form = RegForm(request.POST)
        rform = RegForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,'User registerd')
            return redirect(loginpage)
    else:
        form = RegForm()
    return render(request,'registeruser.html',{'form':form})
def techprofileview(request):
    usr = request.user
    pro = TechnicianProfile.objects.get(user = usr)
    print(usr)
    
    return render(request,'techprofile.html',{'pro':pro})
def clintprofileview(request):
    usr = request.user
    pro = ClientProfile.objects.get(user = usr)
    print(usr)
    
    return render(request,'clintprofile.html',{'pro':pro})
def edittechprofile(request,pid):
    pro = TechnicianProfile.objects.get(id = pid)
    if request.method == 'POST':
        form = TechnicianProfileForm(request.POST,request.FILES,instance=pro)
        if form.is_valid():
            form.save()
            return redirect(techprofileview)
    else:    
        form = TechnicianProfileForm(instance=pro)

    return render(request,'edittechprofile.html',{'form':form})
def editclintprofile(request,pid):
    pro = ClientProfile.objects.get(id = pid)
    if request.method == 'POST':
        form = ClintProfileForm(request.POST,request.FILES,instance=pro)
        if form.is_valid():
            form.save()
            return redirect(clintprofileview)
    else:    
        form = ClintProfileForm(instance=pro)

    return render(request,'editclintprofile.html',{'form':form})
def addcategory(request):
    if request.method == 'POST':
        forms = CategoryForm(request.POST,request.FILES)
        if forms.is_valid():
            forms.save()
            return HttpResponse("Category added")
    else:
        forms = CategoryForm()    
    return render(request,'addcategory.html',{'form':forms}) 
def editcategory(request,cid):
    cat = Category.objects.get(id = cid)
    if request.method == 'POST':
        form = CategoryForm(request.POST,request.FILES, instance=cat)
        if form.is_valid():
            form.save()
            return redirect(allcategory)
    form = CategoryForm(instance=cat)
    return render(request,'editcategory.html',{'form':form})
def deletecategory(request,cid):
    cat = Category.objects.get(id = cid)
    if request.method == 'POST':
        cat.delete()
        return redirect(allcategory)
    return render(request,'deletecategory.html',{'cat':cat})
def allcategory(request):
    cat = Category.objects.all()
    
    return render(request,'viewcategory.html',{'cat':cat})
def categorydetails(request,cid):
    cat = Category.objects.get(id=cid)
    return render(request,'categorydetails.html',{'cat':cat})
# from django.shortcuts import render, redirect
# from django.contrib.auth.decorators import login_required
# from .forms import BookingForm

# @login_required
# def create_booking(request):
#     if request.method == 'POST':
#         form = BookingForm(request.POST)
#         if form.is_valid():
#             booking = form.save(commit=False)
#             booking.customer = request.user  # Automatically link to logged-in user
#             booking.save()
#             return redirect('customer_dashboard')
#     else:
#         form = BookingForm()
    
#     return render(request, 'booking_form.html', {'form': form})
