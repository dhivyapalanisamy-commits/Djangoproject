from django.shortcuts import render

# Create your views here.
def dashboard(request):
    data = {
        'students': 120,
        'courses': 8,
        'revenue': 50000
    }
    return render(request, 'dashboard.html', data)
