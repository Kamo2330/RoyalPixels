from django.shortcuts import render


def home(request):
    return render(request, 'home.html')


def about(request):
    return render(request, 'about.html')


def portfolio(request):
    return render(request, 'portfolio.html')


def services(request):
    return render(request, 'services.html')


def bookings(request):
    return render(request, 'bookings.html')


def testimonials(request):
    return render(request, 'testimonials.html')


def blog_list(request):
    return render(request, 'blog_list.html')


def contact(request):
    return render(request, 'contact.html')

# Create your views here.
