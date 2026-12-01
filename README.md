# Airline Passenger System

## 1. Overview
A secure web application built with Python, Django, and SQLite for managing passengers and their flights and following a Secure Software Development Lifecycle (SSDLC). The main purpose of this website is to provide a secure passengers' information management. The system can create, read, update, and delete (CRUD) passenger records depending on the assigned role in the database. The main security approach is to avoid the different security attacks studied in classes of Secure Web Development. 


## 2. Features and Security Objectives
### 2.1. Features
- **Login:** User can login using the username and password to access the dashboard. 
- **Dashboard:** User can view all the passenger information in a table with information such as Full Name, Flight, Origin, Destination, Departure Date, Seat, Status, and Actions (These actions can change depending on assigned role).
- **Add Passenger:** User can add a new passenger with inputs such as Flight, Full Name, Seat, and Status (This action can change depending on assigned role).
- **Edit Passenger:** User can edit passenger information such as Flight, Full Name, Seat, and Status (This action can change depending on assigned role).
- **Delete Passenger:** User can delete passenger information (This action can change depending on assigned role).
- **Search:** User can search by name in the passenger list. 
- **Logout:** User can logout and come back to the login.  

### 2.2. Security Objectives 
- **Brute-Force & Credential Stuffing Protection:** Blocks login attempts for 15 minutes after 5 consecutive failures.
- **Authentication & Password Management:** Built-in Django authentication using the algorithm PBKDF2-SHA256 to get a password hashing, strong password validators, and basic error messages to prevent providing extra information.
- **Role-Based Access Control (RBAC):** Server-side denies access to users with no login or no roles. There are 4 different roles created for the website: \
    **1. Superuser:** This role has full access to the system and database. \
    **2. Supervisor:** This role has full access to list, add, edit, and delete passenger records. \
    **3. Agent:** This role has only access to list, add, and edit passenger records. They cannot delete a passenger.  \
    **4. Auditor:**  This role has read-only access to passenger records. They cannot add, edit, or delete a passenger. 
- **Input Validation & Sanitization:** An allowlist is applied to validate all data added by the user before it reaches the database preventing special characters and Mass Assignment.
- **SQL Injection (SQLi) Prevention:** Django's ORM parameterizes all received queries from the system so it does not use any raw SQL queries in the code. 
- **Cross-Site Scripting (XSS) Protection:** Prevents JavaScript code injection by rendering any information coming from the database as plain text, applying safe filtering in JS confirmation dialogs, and enforcing server-side allowlist validation.
- **Cross-Site Request Forgery (CSRF) Protection:** Prevents external websites from sending unauthorized HTTP requests to the endpoints of the system using a secret token to access the post forms validating the current user.
- **Session Hardening & Clickjacking Defense:** The website restricts cookie access using cookie settings to HTTP requests only, expires the session when closing the browser, and applies a rule to prevent embedding the website inside a frame. 

## 3. Project Structure
```bash
x26123495_project_swd
├── core/                 # Main project configuration folder containing global settings
│   ├── settings.py       # Security hardening, middleware, session cookies, and django-axes config
│   └── urls.py           # Central URL routing for authentication and protected CRUD views
├── flights/              # Folder to manage the project structure
│   ├── migrations/       # Database schema migrations
│   ├── templates/        # Login, dashboard, and passenger form templates
        ├── pages/
            ├── dashboard.html
            └── passenger_form.html
        ├── registration/ 
            └── login.html
        ── base.html      # Base layout
│   ├── admin.py          # Admin registration for Flight and Passenger models
│   ├── forms.py          # ModelForm with explicit field allowlisting and Bootstrap widgets
│   ├── models.py         # Relational models and RegexValidator allowlists
│   └── views.py          # RBAC-protected CRUD views and ORM search
├── manage.py             # Script created for run the Python 
├── requirements.txt      # Project dependencies (Django, django-axes, bandit)
├── .gitignore            # File to ignore some files in GitHub
└── README.md             # Document to explain deeper the code

```
## 4. Setup and Installation Instructions

**Prerequisites**
- Python 3.10 or higher
- Git

### 4.1. Clone the Repository
 ```bash
git clone https://github.com/jeancacr98/x26123495_project_swd.git
cd x26123495_project_swd
```
### 4.2. Create and Activate a Virtual Environment
 ```bash
python -m venv venv
venv\Scripts\activate
```
### 4.3. Install the Dependencies
 ```bash
pip install -r requirements.txt
```
### 4.4. Create the Database Migrations
 ```bash
python manage.py migrate
```
### 4.5. Create the Administrator
 ```bash
python manage.py createsuperuser
```
### 4.6. Run the Local Server
 ```bash
python manage.py runserver
```
### 4.7. Open the Website
Open your browser and go to http://127.0.0.1:8000/

## 5. Usage Guidelines
 
- **Django Administration:** Go to http://127.0.0.1:8000/admin/ and login with the superuser account. Here it is possible to manage the database and create the supervisor, agent and auditor accounts with their permission groups mentioned before in section 2.2. Also, can create the default flights to set with the passengers. 
- **Login View:** Go to http://127.0.0.1:8000/ and login with any created user (supervisor, agent or auditor). Complete the username and password, and press "Sign In" button. 
- **Dashboard:** After login with any of the created users, all the users can view the passengers list. Depending on the assigned role, there are some extra features such as add, edit and delete passengers. 
- **Search:** All the users can search by name in the passengers list. Type the name and press "Search" button, then press "Clear" button to reset the search. 
- **Add Passenger:** If the logged-in user has permission to add a passenger, there is an "Add Passenger" button in the top-right side to access the form. Complete the fields and press "Save Passenger" button, otherwise, press "Cancel" button.
- **Edit:** If the logged-in user has permission to edit a passenger, there is an "Edit" button next to the passenger information to access the form. Complete the fields and press "Save Passenger" button, otherwise, press "Cancel" button.  
- **Delete:** If the logged-in user has permission to delete a passenger, there is a "Delete" button next to the passenger information. It always appears a confirmation pop-up before delete the passenger, press "Ok" to delete, otherwise, press "Cancel" button.
- **Logout:** Press "Logout" button to come back to the login. 

## 6. Security Improvements

- **Brute-Force Attacks:** `django-axes` package was implemented to block the system for 15 minutes after 5 consecutive failures tracking failed login attempts by username and IP address.
- **Broken Access Control:** All the endpoints were closed using `@login_required`, then the CRUD endpoints where restricted using `@permission_required` separating access depending on the role (superuser, supervisor, agent or auditor) and hiding unauthorized UI actions.
- **SQLi & Input Tampering:** Using `RegexValidator` were created some allowlists (`LETTERS_VALIDATOR` and `ALPHANUMERIC_VALIDATOR`) to avoid special characters. Also, it is used Django's parameterized ORM instead using raw queries to the database. Plus, ModelForm fields to prevent Mass Assignment.  
- **XSS:** Applying automatic HTML escaping (`{{ ... }}`) and `escapejs` filtering in templates to neutralize malicious inputs.
- **CSRF & Clickjacking:** Using `{% csrf_token %}` in all POST forms and logout havin the secret tokent to do any action, restricting record deletion to `@require_POST`, and setting `X_FRAME_OPTIONS = 'DENY'` to block iframe embedding.
- **Cookie Settings & Session Hardening:** `HttpOnly` flags and configured `SESSION_EXPIRE_AT_BROWSER_CLOSE = True` for hardened session and CSRF cookies.

## 7. Testing Process

The application was tested manually following the security procedures studied in the course Secure Web Development. Also, the static code analysis was applied to confirm that all security controls behave as expected:

- **Static Code Verification (SAST):** The code was scanned using Bandit tool `bandit -r . -x ./venv` getting 0 high-severity, 0 medium-severity and 1 low-severity vulnerability (B105). This identified vulnerability is the `SECRET_KEY` in in settings.py, which is acceptable since the application runs locally in a development environment.
- **Authentication (Browser):** Several tests were run in the login/logout flows confirming that unauthenticated requests to protected routes (dashboard, add passenger or edit) redirect to login when they do not have the permissions. 
- **Brute-Force:** Doing 5 consecutive failed attempts confirmed that `django-axes` blocked the login access for 15 minutes. 
- **CSRF & Endapoint Validation (Postman):** Sent unauthorized POST requests to login and delete passenger without a valid CSRF token, confirming that the server blocks them with HTTP `403 Forbidden`.
- **RBAC:** Manually, each user were tested (supervisor, agent and auditor) in the UI and via direct URL access to restricted endpoints (add, edit or delete) confirming the server blocks unauthorized requests with an HTTP `403 Forbidden` response.
- **Input Validations & Injection Tests:** Special characters, `<script>` tags, and SQL payloads (`' OR 1=1`) were tried to submit, but all malicious inputs were rejected by `RegexValidator` or added as plain text.
- **Session & Frame Inspection:** Using Browser Tools the session and CSRF cookies were verified to include the `HttpOnly` flag. Also, using `X-Frame-Options: DENY` prevents loading the site in an external frame.

## 8. Contributions and References

This project was developed individually for the Secure Web Development module at the National College of Ireland (NCI). Frameworks, libraries, and tools used in the development and security testing of the application were:

- **[Python (v3.12.10)](https://www.python.org/):** Main programming language used for backend logic.
- **[Django (v6.1.3)](https://www.djangoproject.com/):** Main web framework used for architecture, ORM parameterized queries, authentication, RBAC permissions, input validation, and built-in CSRF/XSS protections.
- **[SQLite (v3.49.1)](https://www.sqlite.org/):** Relational database used to manage user accounts, role permissions, and passenger/flight records.
- **[django-axes (v9.1.0)](https://django-axes.readthedocs.io/):** Third-party Django security library used to monitor failed login attempts and block access.
- **[Bootstrap 5 (v5.3.2)](https://getbootstrap.com/):** Frontend CSS framework loaded with SRI checks.
- **[Bandit (v1.9.4)](https://bandit.readthedocs.io/):** Static Application Security Testing (SAST) tool used to analyze the code of the project.
- **[Postman (v12.38.5)](https://www.postman.com/):** API testing tool used to verify CSRF enforcement and unauthorized endpoint restrictions.
- **[OWASP Top 10 (2021)](https://owasp.org/www-project-top-ten/):** Security standard used to identify and mitigate common web application vulnerabilities.