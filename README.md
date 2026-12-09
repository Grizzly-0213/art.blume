React + Django + PostgreSQL Project

A full-stack web application built using React (Vite) for the frontend, Django REST Framework for the backend, and PostgreSQL for database management.

Tech Stack
Frontend: React.js, Vite
Backend: Python, Django, Django REST Framework
Database: PostgreSQL
API Communication: REST API
CORS: django-cors-headers
Project Structure
text
art.blume/
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
│
├── Backend/
│   ├── config/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── ...
│   │
│   ├── api/
│   │   ├── migrations/
│   │   ├── models.py
│   │   ├── views.py
│   │   └── seed.py
│   │
│   ├── venv/
│   ├── manage.py
│   └── requirements.txt
│
└── README.md

Prerequisites

Make sure you have installed:

Python 3.10 or later
Node.js and npm
PostgreSQL
Git (optional)
1. Clone the Repository
bash
git clone YOUR_REPOSITORY_URL
cd art.blume


If you already have the project downloaded, simply open its root directory.

2. PostgreSQL Database Setup

Open PostgreSQL using pgAdmin or the PostgreSQL terminal.

Create a database:

sql
CREATE DATABASE myproject_db;


Configure the database credentials in:

Backend/config/settings.py

python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'myproject_db',
        'USER': 'postgres',
        'PASSWORD': 'your_postgresql_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}


Replace the username and password with your PostgreSQL credentials.

3. Backend Setup (Django)

Open a terminal in the project root.

Navigate to the backend:

bash
cd Backend

Create Virtual Environment
bash
python -m venv venv

Activate Virtual Environment

Windows CMD:

bash
venv\Scripts\activate


Windows PowerShell:

powershell
.\venv\Scripts\Activate.ps1


Linux/macOS:

bash
source venv/bin/activate

Install Dependencies
bash
pip install -r requirements.txt


If requirements.txt does not exist yet, install the packages:

bash
pip install django djangorestframework django-cors-headers "psycopg[binary]"

Apply Database Migrations
bash
python manage.py makemigrations
python manage.py migrate

Insert Demo Data

Open the Django shell:

bash
python manage.py shell


Run:

python
from api.seed import seed_demo_data
seed_demo_data()


Exit the shell:

python
exit()


This inserts sample records into PostgreSQL without creating duplicate records when executed again.

Start Django Server
bash
python manage.py runserver


Backend URL:

http://127.0.0.1:8000/

4. Frontend Setup (React)

Open a second terminal.

Navigate to the frontend:

bash
cd frontend


Install dependencies:

bash
npm install


Start the React development server:

bash
npm run dev


Frontend URL:

http://localhost:5173/

5. API Endpoints
Method	Endpoint	Description
GET	/api/	Backend welcome message
GET	/db/	Retrieve PostgreSQL demo records
Test API

Open the following URL in your browser:

http://127.0.0.1:8000/db/

Expected response:

json
{
    "total_records": 8,
    "data": [
        {
            "id": 1,
            "name": "John Smith",
            "email": "john@gmail.com",
            "city": "Kathmandu"
        }
    ]
}


The actual response contains all available database records.

6. Run the Complete Project

You need two separate terminals.

Terminal 1 – Backend

bash
cd Backend
venv\Scripts\activate
python manage.py runserver


Terminal 2 – Frontend

bash
cd frontend
npm run dev


Open your browser:

http://localhost:5173/

The React frontend fetches data from the Django REST API, which retrieves records from PostgreSQL.

7. CORS Configuration

Make sure Backend/config/settings.py contains:

python
INSTALLED_APPS = [
    # Default Django apps
    'rest_framework',
    'corsheaders',
    'api',
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    # Default Django middleware
]

CORS_ALLOWED_ORIGINS = [
    "http://localhost:5173",
]

8. Useful Commands
Command	Purpose
npm install	Install frontend dependencies
npm run dev	Start React development server
pip install -r requirements.txt	Install backend dependencies
python manage.py runserver	Start Django server
python manage.py makemigrations	Generate database migrations
python manage.py migrate	Apply database migrations
python manage.py createsuperuser	Create Django admin account
python manage.py shell	Open Django interactive shell
Notes
Ensure PostgreSQL is running before starting Django.
Keep your database credentials private.
Do not commit your virtual environment (venv/) or node_modules/.
Do not commit .env files containing passwords or secrets.
Run both frontend and backend servers to use the complete application.

Happy Coding!