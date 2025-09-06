from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from dashboard.services import api_service

@login_required
def certificate_list(request):
    """List user's certificates"""
    token = request.session.get('api_token')
    
    # Sample certificates data
    certificates = [
        {
            'id': 1,
            'event_name': 'Tech Conference 2024',
            'issued_date': '2024-08-15',
            'certificate_code': 'TC2024-001'
        },
        {
            'id': 2,
            'event_name': 'Digital Marketing Summit',
            'issued_date': '2024-07-20',
            'certificate_code': 'DMS2024-002'
        }
    ]
    
    context = {
        'certificates': certificates
    }
    
    return render(request, 'certificates/list.html', context)

@login_required
def certificate_detail(request, certificate_id):
    """Certificate detail view"""
    context = {
        'certificate_id': certificate_id
    }
    return render(request, 'certificates/detail.html', context)

@login_required
def download_certificate(request, certificate_id):
    """Download certificate PDF"""
    # This would normally generate and return a PDF
    return HttpResponse(f'Certificate {certificate_id} download would start here', content_type='text/plain')
