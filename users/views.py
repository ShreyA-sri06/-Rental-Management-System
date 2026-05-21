from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.http import JsonResponse
from .models import User, Profile
from django.contrib.auth.decorators import login_required
from properties.models import Property
from bookings.models import PropertyView
from .forms import ProfileForm, UserForm
from django.contrib import messages



def home(request):
    return render(request, 'index.html')

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        role = request.POST['role']
        user = authenticate(request, username=username, password=password)

        if user is not None and user.role == 'user':
            login(request, user)
            return redirect('home')

    return render(request, 'register.html')

def check_username(request):
    username = request.GET.get('username', None)
    data = {
        'exists': User.objects.filter(username=username).exists()
    }
    return JsonResponse(data)

# def login_view(request):
#     if request.method == 'POST':
#         # ... (your existing code to get username/password)
#         username = request.POST['username']
#         password = request.POST['password']
#         user = authenticate(request, username=username, password=password)
#         if user is not None:
#             login(request, user)  # <--- THIS LINE IS MANDATORY
#             return redirect('property_list')
  
def login_view(request):
    if request.method == 'POST':
        # ... your existing logic to handle login ...
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('property_list')
        else:
            # Handle invalid login
            return render(request, 'login.html', {'error': 'Invalid credentials'})
            
    # --- THIS IS THE FIX ---
    # You must return something even if it's just a GET request!
    return render(request, 'login.html')

def custom_logout(request):
    logout(request)
    # Redirecting to your home page or login page
    return redirect('login') # This forces the old account to exit
    # ... rest of your login logic


@login_required
def profile_view(request):
    user = request.user

    # Profile-safe access (Profile may not exist for every user)
    profile = getattr(user, 'profile', None)

    # Recent viewed properties history
    view_qs = PropertyView.objects.filter(user=user).select_related('property').order_by('-viewed_at')[:6]
    recent_views = []
    for view in view_qs:
        prop = view.property
        img = None
        try:
            if prop.image and hasattr(prop.image, 'url'):
                img = prop.image.url
        except Exception:
            img = None
        recent_views.append({
            'image_url': img or 'https://via.placeholder.com/112x64.png?text=Property',
            'title': prop.title,
            'location': prop.location,
            'price': f"₹{prop.price}",
            'type': prop.get_property_type_display() if hasattr(prop, 'get_property_type_display') else prop.property_type,
            'pk': prop.pk,
        })

    context = {
        'user': user,
        'profile': profile,
        'recent_views': recent_views,
    }

    return render(request, 'profile.html', context)


@login_required
def profile_edit(request):
    user = request.user
    profile, _ = Profile.objects.get_or_create(user=user)

    if request.method == 'POST':
        uform = UserForm(request.POST, instance=user)
        pform = ProfileForm(request.POST, request.FILES, instance=profile)
        if uform.is_valid() and pform.is_valid():
            uform.save()
            pform.save()
            messages.success(request, 'Profile updated successfully.')
            return redirect('profile')
    else:
        uform = UserForm(instance=user)
        pform = ProfileForm(instance=profile)

    return render(request, 'profile_edit.html', {'uform': uform, 'pform': pform})
# def user_login(request):
#     if request.method == 'POST':
#         username = request.POST['username']
#         password = request.POST['password']
#         user = authenticate(request, username=username, password=password)

#         if user is not None and user.role == 'user':
#             login(request, user)
#             return redirect('home')

#     return render(request, 'login.html')
