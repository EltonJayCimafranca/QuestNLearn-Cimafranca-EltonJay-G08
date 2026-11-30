# QuestNLearn
### Learn Something. Build Your Skills.

## Project Overview

QuestNLearn is a web-based learning management and tracking system designed for students who want to develop new skills and organize their personal learning goals.

The system allows students to manage their skills, create learning goals, set milestones, and monitor their progress in one place. It helps students stay organized and maintain focus on their learning journey.

## Core Feature

### Learning Goal and Milestone Tracking

The core feature allows students to:

- Create learning goals based on their existing skills.
- View their personal learning goals.
- Edit and delete learning goals.
- Add milestones to individual goals.
- Mark milestones as completed.
- Monitor their progress through a progress indicator.

## Main Features

### Account Management
- User registration
- User login and logout
- Role-based dashboards
- User profile management

### Skill Management
- Create, view, edit, and delete personal skills.
- Organize skills using categories.

### Learning Goal and Milestone Tracking
- Create and manage learning goals.
- Associate goals with existing skills.
- Add and manage milestones.
- Track completed milestones and goal progress.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Django 6.1.3 | Backend web framework |
| HTML | Web page structure |
| CSS | Web page styling |
| Django Templates | Frontend rendering |
| PostgreSQL | Database |
| Supabase | PostgreSQL database hosting |
| Psycopg 3 | PostgreSQL database adapter |
| Git and GitHub | Version control and repository hosting |

## Project Structure

```text
QuestNLearn/
├── accounts/
├── config/
├── dashboard/
├── goals/
├── skills/
├── static/
├── templates/
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/EltonJayCimafranca/QuestNLearn-Cimafranca-EltonJay-G08.git
cd QuestNLearn-Cimafranca-EltonJay-G08
```

### 2. Create a Virtual Environment

```bash
py -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\Activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory of the project.

Add your Supabase PostgreSQL database credentials and Django secret key:

```env
SECRET_KEY=your_django_secret_key
DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_HOST=your_database_host
DB_PORT=5432
```

Replace the sample values with your actual credentials.

**Important:** Keep your `.env` file private. Never commit it to GitHub.

### 5. Apply Database Migrations

```bash
py manage.py migrate
```

### 6. Create an Administrator Account

```bash
py manage.py createsuperuser
```

Follow the instructions to create an administrator account.

### 7. Run the Development Server

```bash
py manage.py runserver
```

Open the application in your browser:

http://127.0.0.1:8000/

## Database Configuration

QuestNLearn uses PostgreSQL hosted through Supabase.

Django ORM models and migrations are used to manage database tables and relationships. Database credentials are loaded from environment variables in the `.env` file.

## Project Information

- **Project Name:** QuestNLearn
- **Project Tagline:** Learn Something. Build Your Skills.
- **Course:** Bachelor of Science in Information Technology
- **Section:** G08
- **Developer:** Elton Jay Cimafranca
- **Repository:** [QuestNLearn on GitHub](https://github.com/EltonJayCimafranca/QuestNLearn-Cimafranca-EltonJay-G08)