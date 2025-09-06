from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .services import api_service
import json

def home(request):
    """Landing page untuk user yang belum login"""
    if request.user.is_authenticated:
        return redirect('dashboard:dashboard')
    
    return render(request, 'dashboard/landing.html')

@login_required
def dashboard(request):
    """Dashboard utama untuk user yang sudah login"""
    # Get token from session
    token = request.session.get('api_token')
    
    if not token:
        messages.error(request, 'Session expired. Please login again.')
        return redirect('users:login')
    
    # Get dashboard data
    stats = api_service.get_dashboard_stats(token)
    upcoming_events = api_service.get_my_registrations(token, {'limit': 5})
    
    context = {
        'stats': stats,
        'upcoming_events': upcoming_events.get('items', []),
        'user_name': request.user.get_full_name() or request.user.username,
    }
    
    return render(request, 'dashboard/dashboard.html', context)

def analytics(request):
    """Analytics page dengan charts"""
    token = request.session.get('api_token')
    
    if not token:
        messages.error(request, 'Session expired. Please login again.')
        return redirect('users:login')
    
    # Get analytics data
    stats = api_service.get_dashboard_stats(token)
    
    # Sample data untuk charts
    monthly_events = [
        {'month': 'Jan', 'events': 12, 'participants': 245},
        {'month': 'Feb', 'events': 18, 'participants': 367},
        {'month': 'Mar', 'events': 15, 'participants': 298},
        {'month': 'Apr', 'events': 22, 'participants': 445},
        {'month': 'May', 'events': 19, 'participants': 389},
        {'month': 'Jun', 'events': 25, 'participants': 512},
    ]
    
    top_events = [
        {'name': 'Tech Conference 2024', 'participants': 512},
        {'name': 'Digital Marketing Summit', 'participants': 445},
        {'name': 'AI Workshop Series', 'participants': 389},
        {'name': 'Startup Pitch Day', 'participants': 367},
        {'name': 'Web Development Bootcamp', 'participants': 298},
    ]
    
    context = {
        'stats': stats,
        'monthly_events': json.dumps(monthly_events),
        'top_events': top_events,
    }
    
    return render(request, 'dashboard/analytics.html', context)
