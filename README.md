# Problem-1-The-Smart-Shopper-s-Dilemma

Smart Shopping Assistant API
A high-performance Django REST API for real-time product information retrieval from Google Shopping, designed for smart shopping applications with optimizations for speed and scalability.

🚀 Features
Real-time Product Search: Instant product information from Google Shopping

RESTful API: Clean JSON endpoints with Django REST Framework

Admin Dashboard: Full Django admin interface for data management

Caching System: In-memory caching for improved performance

Async Ready: Prepared for Celery background tasks

Rate Limiting: Built-in request throttling

Scalable Architecture: Designed for horizontal scaling

📦 Installation
Prerequisites
Python 3.8+

pip (Python package manager)

Step-by-Step Setup
Clone the repository:

bash
git clone https://github.com/yourusername/smart-shopping-assistant.git
cd smart-shopping-assistant
Create and activate virtual environment:

bash
# On Windows
python -m venv venv
venv\Scripts\activate.bat

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
Install dependencies:

bash
pip install -r requirements.txt
Run migrations:

bash
python manage.py migrate
Create superuser (optional, for admin access):

bash
python manage.py createsuperuser
Start development server:

bash
python manage.py runserver
🛠️ API Endpoints
Search Products
text
GET /api/products/search/?query=peanut+butter
Response:

json
{
  "query": "peanut butter",
  "results": [
    {
      "name": "365 WholeFoods Organic Peanut Butter",
      "brand": "365 WholeFoods",
      "price": 5.99,
      "currency": "USD",
      "weight": "16 oz",
      "source": "Google Shopping"
    }
  ],
  "source": "cache",
  "response_time": 0.05
}
Admin Dashboard
text
GET /admin/
Access the Django admin interface to manage product data and queries.

🏗️ Project Structure
text
smart-shopping-assistant/
├── shopping_assistant/          # Django project
│   ├── settings.py             # Project configuration
│   ├── urls.py                 # Main URL routing
│   ├── wsgi.py                 # WSGI application
│   └── celery.py               # Celery configuration
├── products/                   # Main application
│   ├── models.py              # Database models
│   ├── views.py               # API views
│   ├── urls.py                # App URL routing
│   ├── utils.py               # Scraping and parsing utilities
│   └── tasks.py               # Celery background tasks
├── manage.py                  # Django management script
├── requirements.txt           # Python dependencies
└── README.md                 # This file
🔧 Configuration
Environment Variables
Create a .env file for environment-specific settings:

ini
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
Key Settings
Caching: Uses Django's LocMemCache for development

Database: SQLite by default (easily switchable to PostgreSQL)

Rate Limiting: 100 requests/day for anonymous users

Timeout: 10 seconds for external API requests

🚀 Deployment
Production Setup
Set DEBUG to False in settings.py

Use PostgreSQL for production database:

python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_db_name',
        'USER': 'your_db_user',
        'PASSWORD': 'your_db_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
Configure Redis for caching and Celery:

python
CACHES = {
    "default": {
        "BACKEND": "django_redis.cache.RedisCache",
        "LOCATION": "redis://127.0.0.1:6379/1",
        "OPTIONS": {
            "CLIENT_CLASS": "django_redis.client.DefaultClient",
        }
    }
}

CELERY_BROKER_URL = 'redis://localhost:6379/0'
Docker Deployment
bash
docker-compose up -d
🧪 Testing
Run the development server:

bash
python manage.py runserver
Test the API endpoints:

bash
# Test product search
curl "http://localhost:8000/api/products/search/?query=organic+tea"

# Test admin panel (after creating superuser)
open http://localhost:8000/admin/
Run system checks:

bash
python manage.py check
🤝 Contributing
Fork the repository

Create a feature branch: git checkout -b feature/amazing-feature

Commit changes: git commit -m 'Add amazing feature'

Push to branch: git push origin feature/amazing-feature

Open a Pull Request

Development Guidelines
Follow PEP 8 style guide

Write tests for new features

Update documentation accordingly

Use meaningful commit messages

📊 Performance Optimizations
Caching Layer: Reduces redundant external API calls

Efficient Parsing: Optimized HTML parsing with BeautifulSoup

Connection Pooling: Reusable HTTP connections

Database Indexing: Optimized query performance

Rate Limiting: Prevents API abuse

🛡️ Security Features
CSRF protection enabled

SQL injection prevention

XSS protection headers

Rate limiting on API endpoints

Secure password hashing

📈 Monitoring
Check system health:

bash
python manage.py check --deploy
View recent search history:

bash
python manage.py shell
>>> from products.models import ProductQuery
>>> ProductQuery.objects.all().count()
🐛 Troubleshooting
Common Issues
Django not found: Activate virtual environment

Migration errors: Run python manage.py migrate

Admin warnings: Ensure all middleware is properly configured

Import errors: Check INSTALLED_APPS in settings.py

Debug Mode
Set DEBUG = True in settings.py for detailed error messages.

📝 License
This project is licensed under the MIT License - see the LICENSE file for details.

🙏 Acknowledgments
Django REST Framework team

BeautifulSoup for HTML parsing

Google Shopping for product data

Redis for caching solutions

📞 Support
For support, please open an issue on GitHub or contact the development team.
