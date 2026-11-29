from pathlib import Path

# Base directory of the project
BASE_DIR = Path(__file__).resolve().parent.parent

# VULNERABILITY: This secret key must be secret in production
SECRET_KEY = 'django-insecure-d0_yia42sb#7&qp#i!&ne=2b@v^&!^@i#-n(x#tbdmk8z0vh18'

# Debug must be disabled in production
DEBUG = True

ALLOWED_HOSTS = []


# Installed applications, in this case, flights and axes were added
INSTALLED_APPS = [
    #Admin app to manage the database
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    #Application for mananegment of flights and passengers
    'flights',
    #Brute-force login protection
    'axes',
]

#Filters for HTTP requests before the views
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    #Validate the tokens
    'django.middleware.csrf.CsrfViewMiddleware',
    #Identify the user and roles
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    #Block the clickjacking
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    #intercept brute force logins
    'axes.middleware.AxesMiddleware',
]

ROOT_URLCONF = 'core.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'core.wsgi.application'


# SQLite Database configuration
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'

MAILERS = {
    'default': {
        'BACKEND': 'django.core.mail.backends.console.EmailBackend',
    },
}

#Auth and Security Redirection
#URL for unauthenticated users
LOGIN_URL = '/login/'
#Successful login
LOGIN_REDIRECT_URL = '/'
#After log out
LOGOUT_REDIRECT_URL = '/login/'

#Cookies Protection
SESSION_COOKIE_HTTPONLY = True
CSRF_COOKIE_HTTPONLY = True
SESSION_EXPIRE_AT_BROWSER_CLOSE = True
X_FRAME_OPTIONS = 'DENY'

#Brute-force and Credential Stuffing protection
AUTHENTICATION_BACKENDS = [
    'axes.backends.AxesStandaloneBackend',
    'django.contrib.auth.backends.ModelBackend',
]

#Block with axes (5 failed attempts)
AXES_FAILURE_LIMIT = 5 
AXES_COOLOFF_TIME = 0.25 
AXES_LOCKOUT_PARAMETERS = ['username', 'ip_address']
AXES_RESET_ON_SUCCESS = True  