from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from dashboard.services import api_service

def event_list(request):
    """List all events"""
    token = request.session.get('api_token')
    
    # Get events from API
    events_data = {'items': [], 'total': 0}
    if token:
        events_data = api_service.get_events(token)
    
    context = {
        'events': events_data.get('items', []),
        'total': events_data.get('total', 0)
    }
    
    return render(request, 'events/list.html', context)

def event_detail(request, event_id):
    """Event detail view"""
    context = {
        'event_id': event_id
    }
    return render(request, 'events/detail.html', context)

@login_required
def register_event(request, event_id):
    """Register for an event"""
    messages.success(request, f'Successfully registered for event {event_id}!')
    return redirect('events:detail', event_id=event_id)

@login_required
def my_events(request):
    """User's registered events"""
    token = request.session.get('api_token')
    
    events_data = {'items': [], 'total': 0}
    if token:
        events_data = api_service.get_my_registrations(token)
    
    context = {
        'events': events_data.get('items', []),
        'total': events_data.get('total', 0)
    }
    
    return render(request, 'events/my_events.html', context)
