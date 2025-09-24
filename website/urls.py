from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('portfolio/', views.portfolio, name='portfolio'),
    path('services/', views.services, name='services'),
    path('bookings/', views.bookings, name='bookings'),
    path('testimonials/', views.testimonials, name='testimonials'),
    path('blog/', views.blog_list, name='blog_list'),
    path('contact/', views.contact, name='contact'),
]


