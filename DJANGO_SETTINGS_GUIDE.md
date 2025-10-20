# ⚙️ Django Settings Configuration Guide

This guide explains the Django settings configuration for your Math Tutor application.

## 📋 Current Settings Overview

### **Core Django Settings**

| **Setting** | **Value** | **Purpose** |
|-------------|-----------|-------------|
| `DEBUG` | `True` | Development mode (set to `False` in production) |
| `SECRET_KEY` | From environment | Django security key |
| `ALLOWED_HOSTS` | `localhost,127.0.0.1` | Permitted hostnames |
| `DATABASE` | SQLite | Database configuration |

### **API Configuration**

| **Setting** | **Value** | **Purpose** |
|-------------|-----------|-------------|
| `OPENAI_API_KEY` | From environment | AI problem solving and chat |
| `WOLFRAM_APP_ID` | From environment | Advanced mathematical computations |

### **Math Tutor Specific Settings**

```python
MATH_TUTOR_SETTINGS = {
    'MAX_PROBLEM_LENGTH': 1000,           # Max characters in problem text
    'MAX_IMAGE_SIZE': 10 * 1024 * 1024,   # 10MB max image upload
    'ALLOWED_IMAGE_FORMATS': ['jpg', 'jpeg', 'png', 'gif', 'bmp'],
    'SESSION_TIMEOUT': 3600,              # 1 hour session timeout
    'MAX_STEPS_PER_SOLUTION': 20,         # Max solution steps
    'DEFAULT_TIMEOUT': 30,                # API timeout in seconds
}
```

## 🔧 Settings Configuration

### **1. Environment Variables (.env file)**

Your `.env` file should contain:

```bash
# Django Core Settings
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# API Keys
OPENAI_API_KEY=sk-your-actual-openai-key
WOLFRAM_APP_ID=your-actual-wolfram-app-id

# Database (Optional - defaults to SQLite)
DATABASE_URL=sqlite:///db.sqlite3

# CORS Settings
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000

# Email (Optional)
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
```

### **2. Production Settings**

For production deployment, update these settings:

```python
# In settings.py
DEBUG = config('DEBUG', default=False, cast=bool)
SECRET_KEY = config('SECRET_KEY')  # Required in production
ALLOWED_HOSTS = config('ALLOWED_HOSTS').split(',')

# Security settings for production
SECURE_SSL_REDIRECT = True
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
```

### **3. Database Configuration**

#### **Development (SQLite - Default):**
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

#### **Production (PostgreSQL):**
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': config('DB_NAME'),
        'USER': config('DB_USER'),
        'PASSWORD': config('DB_PASSWORD'),
        'HOST': config('DB_HOST', default='localhost'),
        'PORT': config('DB_PORT', default='5432'),
    }
}
```

## 🚀 Performance Optimizations

### **1. Caching Configuration**

```python
# Redis Cache (Production)
CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': config('REDIS_URL', default='redis://127.0.0.1:6379/1'),
        'OPTIONS': {
            'CLIENT_CLASS': 'django_redis.client.DefaultClient',
        }
    }
}

# Local Memory Cache (Development)
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
        'LOCATION': 'unique-snowflake',
    }
}
```

### **2. Static Files Configuration**

```python
# Static files
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [
    BASE_DIR / 'static',
]

# Media files (for uploaded images)
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

## 📊 Logging Configuration

The application includes comprehensive logging:

```python
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {process:d} {thread:d} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'file': {
            'level': 'INFO',
            'class': 'logging.FileHandler',
            'filename': BASE_DIR / 'logs' / 'math_tutor.log',
            'formatter': 'verbose',
        },
        'console': {
            'level': 'DEBUG',
            'class': 'logging.StreamHandler',
            'formatter': 'simple',
        },
    },
    'loggers': {
        'solver': {
            'handlers': ['file', 'console'],
            'level': 'INFO',
            'propagate': True,
        },
    },
}
```

## 🔒 Security Settings

### **Development Security:**
```python
# Basic security
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'
```

### **Production Security:**
```python
# Enhanced security for production
SECURE_SSL_REDIRECT = True
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
```

## 🌐 CORS Configuration

For frontend-backend communication:

```python
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",      # React development server
    "http://127.0.0.1:3000",     # Alternative localhost
    "https://yourdomain.com",     # Production domain
]

CORS_ALLOW_CREDENTIALS = True
CORS_ALLOW_ALL_ORIGINS = False  # Only in development
```

## 📧 Email Configuration

### **Development (Console Backend):**
```python
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```

### **Production (SMTP):**
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = config('EMAIL_HOST')
EMAIL_PORT = config('EMAIL_PORT', default=587, cast=int)
EMAIL_USE_TLS = config('EMAIL_USE_TLS', default=True, cast=bool)
EMAIL_HOST_USER = config('EMAIL_HOST_USER')
EMAIL_HOST_PASSWORD = config('EMAIL_HOST_PASSWORD')
```

## 🔧 Django REST Framework Settings

```python
REST_FRAMEWORK = {
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer',
    ],
    'DEFAULT_PARSER_CLASSES': [
        'rest_framework.parsers.JSONParser',
        'rest_framework.parsers.MultiPartParser',  # For file uploads
        'rest_framework.parsers.FormParser',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.AllowAny',  # Change for production
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20,
    'DEFAULT_THROTTLE_CLASSES': [
        'rest_framework.throttling.AnonRateThrottle',
        'rest_framework.throttling.UserRateThrottle'
    ],
    'DEFAULT_THROTTLE_RATES': {
        'anon': '100/hour',
        'user': '1000/hour'
    }
}
```

## 🚀 Deployment Settings

### **Environment-Specific Settings**

Create separate settings files:

```python
# settings/base.py - Common settings
# settings/development.py - Development settings
# settings/production.py - Production settings
```

### **Production Checklist**

- [ ] Set `DEBUG = False`
- [ ] Configure proper `SECRET_KEY`
- [ ] Set `ALLOWED_HOSTS` with your domain
- [ ] Configure production database
- [ ] Set up static file serving
- [ ] Configure HTTPS/SSL
- [ ] Set up proper logging
- [ ] Configure email backend
- [ ] Set up monitoring and error tracking

## 🐛 Troubleshooting

### **Common Issues:**

#### **"ModuleNotFoundError: No module named 'decouple'"**
```bash
pip install python-decouple
```

#### **"Invalid SECRET_KEY"**
- Generate a new secret key: `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"`
- Update your `.env` file

#### **CORS Errors**
- Check `CORS_ALLOWED_ORIGINS` includes your frontend URL
- Verify frontend is making requests to correct backend URL

#### **Database Errors**
- Run migrations: `python manage.py migrate`
- Check database permissions and connection

### **Testing Settings**

```bash
# Test Django configuration
python manage.py check

# Test database connection
python manage.py dbshell

# Test static files
python manage.py collectstatic --dry-run
```

## 📝 Best Practices

1. **Never commit secrets** to version control
2. **Use environment variables** for sensitive data
3. **Separate settings** for development/production
4. **Regular security updates** for Django and dependencies
5. **Monitor logs** for errors and performance issues
6. **Backup database** regularly
7. **Use HTTPS** in production
8. **Set up monitoring** and alerting

---

**Your Django settings are now properly configured for the Math Tutor application!** 🎉





