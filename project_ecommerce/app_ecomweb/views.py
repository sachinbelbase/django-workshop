from django.shortcuts import render
from django.http import HttpResponse

def landing_page(request):
     context = {
          "title":"Django Workshop",
          "subtitle":"NCIT | BCA",
          "message":"Welocme to the Django Workshop. This is simple landing page for the e-commerce project.",
          "year":2026
     }
     return render(request, "landing.html", context=context)

def about_page(request):
     context = {
          "title":"About US",
          "products": ["Product 1", "Product 2", "Product 3"]
     }
     return render(request, 'pages/about.html', context=context)

def faq_page(request):
     return HttpResponse('<h1>FAQ Page</h1>')