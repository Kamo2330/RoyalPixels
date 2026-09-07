from django.shortcuts import render

PORTFOLIO_ITEMS = [
    {
        'src': 'images/portfolio/wedding-01.png',
        'alt': 'Mixed-race couple walking at golden hour',
        'category': 'weddings',
        'title': 'Golden Hour Ceremony',
    },
    {
        'src': 'images/portfolio/wedding-02.png',
        'alt': 'Wedding rings detail shot',
        'category': 'weddings',
        'title': 'Ring Details',
    },
    {
        'src': 'images/portfolio/portrait-01.png',
        'alt': 'Studio portrait of a Black woman',
        'category': 'portraits',
        'title': 'Studio Portrait',
    },
    {
        'src': 'images/portfolio/portrait-02.png',
        'alt': 'Outdoor lifestyle portrait of an East Asian man',
        'category': 'portraits',
        'title': 'Natural Light Portrait',
    },
    {
        'src': 'images/portfolio/event-01.png',
        'alt': 'Diverse guests toasting at a celebration',
        'category': 'events',
        'title': 'Celebration Toast',
    },
    {
        'src': 'images/portfolio/event-02.png',
        'alt': 'Black performer under stage spotlight',
        'category': 'events',
        'title': 'Stage Spotlight',
    },
    {
        'src': 'images/portfolio/product-01.png',
        'alt': 'Luxury perfume bottle product shot',
        'category': 'product',
        'title': 'Product Still',
    },
    {
        'src': 'images/portfolio/lifestyle-01.png',
        'alt': 'Coffee and notebook by a window',
        'category': 'lifestyle',
        'title': 'Morning Lifestyle',
    },
    {
        'src': 'images/portfolio/lifestyle-02.png',
        'alt': 'Middle Eastern woman in city dusk fashion shot',
        'category': 'lifestyle',
        'title': 'City Dusk',
    },
]


def home(request):
    featured = PORTFOLIO_ITEMS[:4]
    return render(request, 'home.html', {'featured': featured})


def about(request):
    return render(request, 'about.html')


def portfolio(request):
    return render(request, 'portfolio.html', {'items': PORTFOLIO_ITEMS})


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
