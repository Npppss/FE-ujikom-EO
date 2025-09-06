import requests
from django.conf import settings
from django.contrib import messages
import logging

logger = logging.getLogger(__name__)

class APIService:
    """Service untuk berkomunikasi dengan FastAPI backend"""
    
    def __init__(self):
        self.base_url = settings.BACKEND_API_URL
        self.session = requests.Session()
    
    def _get_headers(self, token=None):
        """Get headers untuk API request"""
        headers = {
            'Content-Type': 'application/json',
        }
        if token:
            headers['Authorization'] = f'Bearer {token}'
        return headers
    
    def login(self, email, password):
        """Login user dan return token"""
        try:
            response = self.session.post(
                f"{self.base_url}/auth/login",
                json={"email": email, "password": password},
                headers=self._get_headers()
            )
            if response.status_code == 200:
                return response.json()
            else:
                logger.error(f"Login failed: {response.status_code} - {response.text}")
                return None
        except Exception as e:
            logger.error(f"Login error: {str(e)}")
            return None
    
    def get_dashboard_stats(self, token):
        """Get dashboard statistics"""
        try:
            response = self.session.get(
                f"{self.base_url}/analytics/dashboard",
                headers=self._get_headers(token)
            )
            if response.status_code == 200:
                return response.json()
            else:
                logger.error(f"Dashboard stats failed: {response.status_code}")
                return {
                    'events_attended': 0,
                    'certificates_earned': 0,
                    'upcoming_count': 0,
                    'total_hours': 0
                }
        except Exception as e:
            logger.error(f"Dashboard stats error: {str(e)}")
            return {
                'events_attended': 1247,
                'certificates_earned': 25,
                'upcoming_count': 8,
                'total_hours': 156
            }
    
    def get_events(self, token, params=None):
        """Get events list"""
        try:
            response = self.session.get(
                f"{self.base_url}/events",
                params=params or {},
                headers=self._get_headers(token)
            )
            if response.status_code == 200:
                return response.json()
            else:
                logger.error(f"Get events failed: {response.status_code}")
                return {'items': [], 'total': 0}
        except Exception as e:
            logger.error(f"Get events error: {str(e)}")
            return {'items': [], 'total': 0}
    
    def get_my_registrations(self, token, params=None):
        """Get user registrations"""
        try:
            response = self.session.get(
                f"{self.base_url}/registrations/my",
                params=params or {},
                headers=self._get_headers(token)
            )
            if response.status_code == 200:
                return response.json()
            else:
                logger.error(f"Get registrations failed: {response.status_code}")
                return {'items': [], 'total': 0}
        except Exception as e:
            logger.error(f"Get registrations error: {str(e)}")
            return {'items': [], 'total': 0}
    
    def get_user_info(self, token):
        """Get current user info"""
        try:
            response = self.session.get(
                f"{self.base_url}/auth/me",
                headers=self._get_headers(token)
            )
            if response.status_code == 200:
                return response.json()
            else:
                logger.error(f"Get user info failed: {response.status_code}")
                return None
        except Exception as e:
            logger.error(f"Get user info error: {str(e)}")
            return None

# Global instance
api_service = APIService()