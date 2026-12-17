# Django Portfolio

A responsive personal portfolio built with Django, HTML, CSS and Bootstrap 5.
Portfolio content is managed through Django Admin.

## 1. Requirements
- Python 3.10+
- pip

## 2. Setup (Windows PowerShell)

```powershell
# Open this folder in VS Code, then run:
py -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
py manage.py migrate
py manage.py createsuperuser
py manage.py runserver
```

If PowerShell blocks activation, use:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

Open:
- Portfolio: http://127.0.0.1:8000/
- Admin panel: http://127.0.0.1:8000/admin/

## 3. Edit portfolio content
Sign in to `/admin/`. Add or edit:
- Profile: name, headline, about, email, phone, location, profile photo and resume
- Skills
- Projects
- Education
- Experience
- Social links

The home page automatically displays the active profile and published items.

## 4. Important
- The project includes sample profile and project content. Update it with your accurate details in Admin before publishing.
- Set `DEBUG = False`, configure `ALLOWED_HOSTS`, use a strong secret key from environment variables, configure HTTPS and a production database before deployment.
- Bootstrap is loaded from its CDN, so an internet connection is needed for Bootstrap styling.
- Uploaded files are stored in `media/` during local development.
