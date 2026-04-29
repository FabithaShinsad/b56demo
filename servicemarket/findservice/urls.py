from django.urls import path
from .views import *
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('homepage',homepage,name='home'),
    path('addcategory',addcategory,name='addcategory'),
    path('allcategory',allcategory,name='allcategory'),
    path('product/<int:cid>',categorydetails,name='categorydetails'),
    path('editpro/<int:cid>',editcategory,name='editcategory'),
    path('deletepro/<int:cid>',deletecategory,name='deletecategory'),
    path('login',loginpage,name='login'),
    path('register',register,name='register'),
    path('techeditprofile/<int:pid>',edittechprofile,name='edittechprofile'),
    path('clinteditprofile/<int:pid>',edittechprofile,name='editclintprofile'),
    path('dashboard-redirect/', dashboard_router, name='dashboard_router'),
    path('admin-dash/', admin_dashboard, name='admin_dashboard'),
    path('tech-dash/', technician_dashboard, name='technician_dashboard'),
    path('client-dash/', customer_dashboard, name='customer_dashboard'),
    # path('book-service/', create_booking, name='create_booking'),

    

]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)