from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import Property
from .forms import SimpleUserCreationForm

def home(request):
    featured_properties = Property.objects.all()[:3]
    return render(request, 'home.html', {'properties': featured_properties})

def property_list(request):
    properties = Property.objects.all()
    
    # Simple search
    query = request.GET.get('q')
    if query:
        properties = properties.filter(location__icontains=query)
        
    prop_type = request.GET.get('type')
    if prop_type:
        properties = properties.filter(property_type=prop_type)
        
    country = request.GET.get('country')
    if country:
        properties = properties.filter(country=country)
        
    return render(request, 'property_list.html', {'properties': properties})

def property_detail(request, pk):
    property = get_object_or_404(Property, pk=pk)
    return render(request, 'property_detail.html', {'property': property})

def mortgage_calculator(request):
    return render(request, 'calculator.html')

def register(request):
    if request.method == 'POST':
        form = SimpleUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = SimpleUserCreationForm()
    return render(request, 'register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def user_logout(request):
    logout(request)
    return redirect('home')

@login_required
def dashboard(request):
    user = request.user
    user_properties = []
    if user.role in ['SELLER', 'AGENT', 'ADMIN']:
        user_properties = Property.objects.filter(owner=user)
    
    return render(request, 'dashboard.html', {
        'user_properties': user_properties
    })
