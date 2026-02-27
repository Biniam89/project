Project created from Blog6 template.

Quick start:

1. Create and activate virtualenv (Windows PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Apply migrations and create superuser:

```powershell
python manage.py migrate
python manage.py createsuperuser
```

4. Run development server:

```powershell
python manage.py runserver
```

Media files will be in the `media/` folder at project root. Templates for the `News` app are in `News/templates/`.
