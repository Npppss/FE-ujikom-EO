# EPICVIBE ORGANIZER - Django Frontend

🎪 Modern event management platform built with Django and Bootstrap, featuring colorful UI and comprehensive event management capabilities.

## ✨ Features

### 🎨 **Colorful Dashboard**
- Beautiful gradient designs with EPICVIBE branding
- Interactive stats cards with hover effects
- Responsive navigation with emoji icons
- Modern Bootstrap 5 components

### 🎪 **Event Management**
- Browse and discover events
- Event registration system
- QR Code attendance tracking
- Event analytics and reporting

### 🏆 **Certificate System**
- Digital certificate generation
- Certificate verification
- Download certificates as PDF
- Achievement tracking

### 🔐 **Authentication**
- Secure login/logout system
- User registration with validation
- Password strength requirements
- Session management with timeout

### 📱 **Mobile Responsive**
- Progressive Web App (PWA) ready
- Mobile-first design approach
- Touch-friendly interface
- Optimized for all screen sizes

## 🚀 **Tech Stack**

- **Backend**: Django 5.2.6
- **Frontend**: Bootstrap 5.3.0
- **Icons**: Font Awesome 6.0.0
- **API Integration**: Django REST Framework
- **Database**: SQLite (development)
- **HTTP Client**: Requests library

## 📦 **Installation**

### 1. **Clone Repository**
```bash
git clone <repository-url>
cd event-organizer-django
```

### 2. **Create Virtual Environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. **Install Dependencies**
```bash
pip install -r requirements.txt
```

### 4. **Database Setup**
```bash
python manage.py migrate
```

### 5. **Run Development Server**
```bash
python manage.py runserver
```

### 6. **Access Application**
- **Frontend**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

## 🔧 **Configuration**

### **Backend API Integration**
Update `settings.py` to configure FastAPI backend:

```python
# Backend API Configuration
BACKEND_API_URL = "http://localhost:8000/api/v1"
```

### **Session Configuration**
```python
# Session timeout (5 minutes)
SESSION_COOKIE_AGE = 300
SESSION_EXPIRE_AT_BROWSER_CLOSE = True
```

## 📁 **Project Structure**

```
event-organizer-django/
├── epicvibe_organizer/          # Main project settings
├── dashboard/                   # Dashboard app
├── events/                      # Events management
├── users/                       # User authentication
├── certificates/                # Certificate system
├── templates/                   # HTML templates
│   ├── base.html               # Base template
│   ├── dashboard/              # Dashboard templates
│   ├── events/                 # Event templates
│   ├── users/                  # Auth templates
│   └── certificates/           # Certificate templates
├── static/                     # Static files
│   ├── css/                    # Custom CSS
│   ├── js/                     # Custom JavaScript
│   └── images/                 # Images
├── media/                      # User uploads
├── requirements.txt            # Dependencies
└── manage.py                   # Django management
```

## 🎨 **Design System**

### **Color Palette**
```css
:root {
    --epicvibe-50: #f0f9ff;
    --epicvibe-100: #e0f2fe;
    --epicvibe-200: #bae6fd;
    --epicvibe-300: #7dd3fc;
    --epicvibe-400: #38bdf8;
    --epicvibe-500: #0ea5e9;
    --epicvibe-600: #0284c7;
    --epicvibe-700: #0369a1;
    --epicvibe-800: #075985;
    --epicvibe-900: #0c4a6e;
}
```

### **Gradient Cards**
- Blue-Purple gradient for primary elements
- Orange-Pink gradient for secondary elements
- Green-Teal gradient for success elements
- Purple-Indigo gradient for info elements

## 🔗 **API Integration**

The Django frontend integrates with FastAPI backend through:

- **Authentication**: Login/logout with JWT tokens
- **Events**: CRUD operations for events
- **Registrations**: Event registration management
- **Certificates**: Certificate generation and verification
- **Analytics**: Dashboard statistics and reports

## 🧪 **Testing**

### **Demo Credentials**
- **Admin**: admin@epicvibe.com / admin123
- **User**: user@epicvibe.com / user123
- **Organizer**: organizer@epicvibe.com / organizer123

### **Test Features**
1. Login with demo credentials
2. Browse colorful dashboard
3. Navigate through events
4. View certificates
5. Test responsive design

## 🚀 **Deployment**

### **Production Settings**
1. Set `DEBUG = False`
2. Configure `ALLOWED_HOSTS`
3. Use PostgreSQL database
4. Setup static files serving
5. Configure HTTPS

### **Environment Variables**
```bash
DJANGO_SECRET_KEY=your-secret-key
DJANGO_DEBUG=False
DATABASE_URL=postgresql://...
BACKEND_API_URL=https://api.yourdomain.com/api/v1
```

## 📱 **PWA Features**

- Offline capability
- App-like experience
- Push notifications
- Home screen installation
- Fast loading with caching

## 🤝 **Contributing**

1. Fork the repository
2. Create feature branch
3. Make changes
4. Test thoroughly
5. Submit pull request

## 📄 **License**

This project is licensed under the MIT License.

## 🎉 **Acknowledgments**

- Bootstrap team for amazing CSS framework
- Font Awesome for beautiful icons
- Django community for excellent documentation
- EPICVIBE team for design inspiration

---

**Built with ❤️ by EPICVIBE Team**

🌟 **Star this repo if you found it helpful!**