from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from dashboard.services import api_service
import re

def login(request):
    """Login view"""
    if request.user.is_authenticated:
        return redirect('dashboard:dashboard')
    
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        # Try to authenticate with backend API
        api_response = api_service.login(email, password)
        
        if api_response and 'access_token' in api_response:
            # Get or create Django user
            try:
                user = User.objects.get(email=email)
            except User.DoesNotExist:
                # Create user if doesn't exist
                username = email.split('@')[0]
                user = User.objects.create_user(
                    username=username,
                    email=email,
                    password=password
                )
            
            # Login user
            auth_login(request, user)
            
            # Store API token in session
            request.session['api_token'] = api_response['access_token']
            request.session['refresh_token'] = api_response.get('refresh_token')
            
            messages.success(request, f'Welcome back, {user.get_full_name() or user.username}! 🎉')
            return redirect('dashboard:dashboard')
        else:
            messages.error(request, 'Invalid email or password. Please try again.')
    
    return render(request, 'users/login.html')

def register(request):
    """Register view"""
    if request.user.is_authenticated:
        return redirect('dashboard:dashboard')
    
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        full_name = request.POST.get('full_name')
        
        # Validation
        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'users/register.html')
        
        # Password strength validation
        if not validate_password_strength(password):
            messages.error(request, 'Password must be at least 8 characters and contain uppercase, lowercase, number, and special character.')
            return render(request, 'users/register.html')
        
        # Check if user already exists
        if User.objects.filter(email=email).exists():
            messages.error(request, 'User with this email already exists.')
            return render(request, 'users/register.html')
        
        # Create user
        try:
            username = email.split('@')[0]
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=full_name.split(' ')[0] if full_name else '',
                last_name=' '.join(full_name.split(' ')[1:]) if full_name and len(full_name.split(' ')) > 1 else ''
            )
            
            messages.success(request, 'Account created successfully! Please login.')
            return redirect('users:login')
            
        except Exception as e:
            messages.error(request, f'Error creating account: {str(e)}')
    
    return render(request, 'users/register.html')

@login_required
def logout(request):
    """Logout view"""
    # Clear session
    request.session.flush()
    auth_logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('dashboard:home')

@login_required
def profile(request):
    """User profile view"""
    token = request.session.get('api_token')
    
    if request.method == 'POST':
        # Update profile
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        
        request.user.first_name = first_name
        request.user.last_name = last_name
        request.user.save()
        
        messages.success(request, 'Profile updated successfully!')
        return redirect('users:profile')
    
    # Get user info from API if available
    user_info = None
    if token:
        user_info = api_service.get_user_info(token)
    
    context = {
        'user_info': user_info
    }
    
    return render(request, 'users/profile.html', context)

def validate_password_strength(password):
    """Validate password strength"""
    if len(password) < 8:
        return False
    
    # Check for uppercase, lowercase, digit, and special character
    if not re.search(r'[A-Z]', password):
        return False
    if not re.search(r'[a-z]', password):
        return False
    if not re.search(r'\d', password):
        return False
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        return False
    
    return True
