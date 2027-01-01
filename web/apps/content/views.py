from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request, 'content/home.html')

def service(request):
    return render(request, 'content/services.html')

def pricing(request):
    return render(request, 'content/pricing.html')
