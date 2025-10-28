A simple todo list app built with Django.

## Stack / Development Environment
- OS: Windows 11
- IDE: VS Code
- Python: 3.13.7
- Virtual Env: .venv (created via python -m venv .venv)
- Package Manager: pip
- Framework: Django (see evidence/django_version.txt)
- Terminal: PowerShell (execution policy: RemoteSigned)
- Project Root: mysite (contains manage.py)

## How to Run (in powershell for me)
```
git clone https://github.com/<your-user>/<your-repo>.git
cd <your-repo>
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver

```
Note: Initially, I built the app using only python. That is only possible on the admin UI.
After running, copy paste the IP and type "/admin" after it.
username: noahm
password: ToDoNoah
