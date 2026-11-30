**Airline Passenger System**

1. Overview
A secure web application built with Python, Django, and SQLite for managing passengers and their flights and following a Secure Software Development Lifecycle (SSDLC). The main purpose of this website is to provide a secure passengers' information management. The system can create, read, update, and delete (CRUD) passenger records depending on the assigned role in the database. The main security approach is to avoid the different security attacks studied in classes of Secure Web Development. 


2. Features and Security Objectives
    2.1. Features
- **Login:** User can login using the username and password to access the dashboard. 
- **Dashboard:** User can view all the passenger information in a table with information such as Full Name, Flight, Origin, Destination, Departure Date, Seat, Status, and Actions (These actions can change depending on assigned role).
- **Add Passenger:** User can add a new passenger with inputs such as Flight, Full Name, Seat, and Status (This action can change depending on assigned role).
- **Edit Passenger:** User can edit passenger information such as Flight, Full Name, Seat, and Status (This action can change depending on assigned role).
- **Delete Passenger:** User can delete passenger information (This action can change depending on assigned role).
- **Search:** User can search by name in the passenger list. 
- **Logout:** User can logout and come back to the login.  

    ###2.2. Security Objectives###
- **Brute-Force & Credential Stuffing Protection:** Blocks login attempts for 15 minutes after 5 consecutive failures.
- **Authentication & Password Management:** Built-in Django authentication using the algorithm PBKDF2-SHA256 to get a password hashing, strong password validators, and basic error messages to prevent providing extra information.
- **Role-Based Access Control (RBAC):** Server-side denies access to users with no login or no roles. There are 4 different roles created for the website: \
    **1. Superuser:** This role has full access to the system and database.
    **2. Supervisor:** This role has full access to list, add, edit, and delete passenger records.
    **3. Agent:** This role has only access to list, add, and edit passenger records. They cannot delete a passenger.  
    **4. Auditor:**  This role has read-only access to passenger records. They cannot add, edit, or delete a passenger.  
- **Input Validation & Sanitization:** An allowlist is applied to validate all data added by the user before it reaches the database preventing special characters and Mass Assignment.
- **SQL Injection (SQLi) Prevention:** Django's ORM parameterizes all received queries from the system so it does not use any raw SQL queries in the code. 
- **Cross-Site Scripting (XSS) Protection:** Prevents JavaScript code injection by rendering any information coming from the database as plain text, applying safe filtering in JS confirmation dialogs, and enforcing server-side allowlist validation.
- **Cross-Site Request Forgery (CSRF) Protection:** Prevents external websites from sending unauthorized HTTP requests to the endpoints of the system using a secret token to access the post forms validating the current user.
- **Session Hardening & Clickjacking Defense:** The website restricts cookie access using cookie settings to HTTP requests only, expires the session when closing the browser, and applies a rule to prevent embedding the website inside a frame. 

Project Structure

Un diagrama o árbol de carpetas del repositorio (core/, flights/, templates/, requirements.txt, manage.py, etc.) explicando brevemente el propósito de cada directorio y archivo clave para facilitar la comprensión de la arquitectura.

Setup and Installation Instructions


Usage Guidelines


Security Improvements


Testing Process

Contributions and References
