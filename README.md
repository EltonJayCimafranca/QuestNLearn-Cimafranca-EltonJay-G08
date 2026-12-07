# QuestNLearn

### Learn Something. Build Your Skills.

**QuestNLearn** is a web-based learning and skill-tracking system designed to help students organize their skills, set personal learning goals, manage milestones, and monitor their learning progress in one place.

The system provides a centralized platform where students can manage their personal skill development and track their progress toward achieving their learning goals.

## Project Information

| Item                | Details                             |
| ------------------- | ----------------------------------- |
| Project Name        | QuestNLearn                         |
| Tagline             | Learn Something. Build Your Skills. |
| Developer           | Elton Jay Cimafranca                |
| Course and Section  | BSIT - G08                          |
| Backend Framework   | Django 6.1.3                        |
| Database            | PostgreSQL                          |
| Database Hosting    | Supabase                            |
| Application Hosting | Render                              |

**Live Application:** https://questnlearn.onrender.com

**GitHub Repository:** https://github.com/EltonJayCimafranca/QuestNLearn-Cimafranca-EltonJay-G08

---

## 1. Project Objectives

QuestNLearn aims to:

- Provide students with a platform to organize and manage their personal skills.
- Allow students to create and manage learning goals based on their existing skills.
- Help students divide learning goals into smaller, manageable milestones.
- Allow students to monitor their progress through completed milestones.
- Provide a centralized dashboard for viewing their learning activities and progress.

## 2. Features and Functionalities

### Account Management

- User registration
- User login and logout
- User profile management
- Role-based dashboard access

### Skill Management

- Create, view, edit, and delete personal skills.
- Organize skills using categories.
- Manage personal skill information.

### Learning Goal Management

- Create learning goals based on existing skills.
- View personal learning goals.
- Edit and delete learning goals.
- Associate learning goals with existing skills.

### Milestone Management

- Add milestones to individual learning goals.
- View milestones under their corresponding goals.
- Mark milestones as completed.
- Monitor learning goal progress based on completed milestones.

### Dashboard

- View learning activities in one place.
- Access skill and learning goal information.
- Monitor learning progress.

## 3. Technologies Used

| Technology       | Purpose                            |
| ---------------- | ---------------------------------- |
| Python           | Main programming language          |
| Django 6.1.3     | Backend web framework              |
| HTML             | Web page structure                 |
| CSS              | Web page styling                   |
| Django Templates | Frontend rendering                 |
| PostgreSQL       | Relational database                |
| Supabase         | PostgreSQL database hosting        |
| Psycopg 3        | PostgreSQL database adapter        |
| Gunicorn         | Production application server      |
| WhiteNoise       | Static file serving                |
| Render           | Application deployment and hosting |
| Git              | Version control                    |
| GitHub           | Source code repository hosting     |

## 4. System Requirements

To run the project locally, the following are required:

- Python 3.14.6 (tested development version)
- pip
- Git
- PostgreSQL database
- A code editor such as Visual Studio Code
- A web browser

The hosted version uses a PostgreSQL database provided by Supabase.

## 5. Project Structure

The project is organized into the following directories and files:

```text
QuestNLearn/
├── accounts/
├── config/
├── dashboard/
├── docs/
├── goals/
├── skills/
├── static/
├── templates/
├── .gitignore
├── manage.py
├── package.json
├── package-lock.json
├── README.md
└── requirements.txt
```

**Directory and file descriptions:**

- `accounts/` - Handles user registration, authentication, and profile-related functionality.
- `config/` - Contains the main Django project settings and URL configuration.
- `dashboard/` - Handles the application's dashboard.
- `docs/` - Contains project documentation and supporting materials.
- `goals/` - Handles learning goals and milestone tracking.
- `skills/` - Handles personal skill and category management.
- `static/` - Contains application static assets such as CSS files.
- `templates/` - Contains Django HTML templates.
- `.gitignore` - Specifies files and directories excluded from Git tracking.
- `manage.py` - Django command-line utility.
- `package.json` and `package-lock.json` - Node.js project configuration and dependency lock files.
- `requirements.txt` - Lists the Python dependencies required by the project.

The `staticfiles/` directory is generated when Django collects static files for deployment and is not included in the main source structure.

## 6. Installation and Local Setup

Follow these steps to run QuestNLearn on a local machine.

### Step 1: Clone the Repository

Open a terminal and execute:

```bash
git clone https://github.com/EltonJayCimafranca/QuestNLearn-Cimafranca-EltonJay-G08.git
```

Navigate to the project directory:

```bash
cd QuestNLearn-Cimafranca-EltonJay-G08
```

### Step 2: Create a Virtual Environment

```bash
py -m venv venv
```

Activate the virtual environment on Windows:

```powershell
venv\Scripts\Activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project's root directory.

Configure the required environment variables using your own local database credentials:

```env
SECRET_KEY=your_django_secret_key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_HOST=your_database_host
DB_PORT=5432
```

Replace the sample values with the appropriate values for your local environment.

The project uses `python-dotenv` to load environment variables from a `.env` file located in the root directory. These variables are used to configure Django settings, database connections, and application security.

For local development, create your own `.env` file using the sample configuration above. The actual credentials should never be committed to the repository.

**Important:** Never share or commit your actual `.env` file, secret key, or database credentials. Make sure your Django settings are configured to load the environment variables before running the application.

### Step 5: Apply Database Migrations

Run the following command to create the required database tables:

```bash
py manage.py migrate
```

### Step 6: Create an Administrator Account

```bash
py manage.py createsuperuser
```

Follow the terminal instructions to create an administrator account.

### Step 7: Start the Development Server

```bash
py manage.py runserver
```

Open the application in your browser:

http://127.0.0.1:8000/

## 7. Database Configuration

QuestNLearn uses **PostgreSQL** as its relational database management system. The production database is hosted through **Supabase**.

The database stores application information such as user accounts, skill categories, personal skills, learning goals, and milestones.

### Main Application Tables

| Table                | Description                                       |
| -------------------- | ------------------------------------------------- |
| `accounts_user`      | Stores user account information.                  |
| `skills_category`    | Stores skill categories.                          |
| `skills_skill`       | Stores users' personal skills.                    |
| `goals_learninggoal` | Stores users' learning goals.                     |
| `goals_milestone`    | Stores milestones associated with learning goals. |

Django also maintains additional system tables for framework functionality, including authentication, permissions, migrations, and sessions.

Database migrations are managed using Django's built-in migration system.

## 8. Automated Testing

QuestNLearn includes automated tests using Django's testing framework.

Run the complete test suite using:

```bash
py manage.py test
```

To run only the goals application tests:

```bash
py manage.py test goals
```

The project previously passed **29 automated tests** during local verification.

The tests cover areas including:

- Login requirements
- Access to personal learning goals
- Protection against accessing another user's records
- Learning goal creation and validation
- Milestone creation
- Milestone completion
- POST-only milestone actions

Testing is used to verify that important application functionalities work as expected and that users can only access their permitted records.

## 9. Deployment

QuestNLearn is deployed using **Render**, while its production PostgreSQL database is hosted through **Supabase**.

### Production Technologies

| Component               | Service             |
| ----------------------- | ------------------- |
| Web Application Hosting | Render              |
| Production Server       | Gunicorn            |
| Static File Handling    | WhiteNoise          |
| Database Hosting        | Supabase PostgreSQL |

### Build Command

```bash
pip install -r requirements.txt && python manage.py collectstatic --noinput
```

### Start Command

```bash
python manage.py migrate && gunicorn config.wsgi:application
```

### Production Environment Variables

The following environment variables are configured in the Render service:

- `SECRET_KEY`
- `DEBUG`
- `ALLOWED_HOSTS`
- `CSRF_TRUSTED_ORIGINS`
- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`
- `DB_HOST`
- `DB_PORT`
- `SECURE_SSL_REDIRECT`

Sensitive environment variable values are stored in the hosting platform and are not included in the repository.

### Live Application

https://questnlearn.onrender.com

## 10. Security and Access Control

QuestNLearn applies Django's built-in security and authentication features.

The application includes:

- Authentication requirements for protected pages.
- User-specific access to personal learning records.
- Server-side validation for submitted information.
- CSRF protection for form submissions.
- Environment-based configuration for sensitive information.
- HTTPS and security settings in the production environment.

Users should only be able to access and manage their own personal learning information.

## 11. Project Scope and Limitations

QuestNLearn focuses on personal skill development and learning goal tracking.

The current project does not include:

- Online courses or class management.
- Messaging or communication between users.
- Online examinations.
- AI-powered learning recommendations.
- Payment processing.
- A dedicated mobile application.

These features are outside the scope of the current implementation.

## 12. Future Enhancements

Possible improvements for future versions include:

- More detailed learning analytics and progress reports.
- Additional dashboard visualizations.
- Notifications and reminders for learning milestones.
- Improved accessibility and mobile responsiveness.
- Additional ways to organize and track personal learning activities.

## 13. Documentation

Additional project documentation and supporting materials are available in the `docs/` directory of the repository.

---

**QuestNLearn**

_Learn Something. Build Your Skills._
