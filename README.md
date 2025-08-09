# Employee Portal (Django)

Two apps:
- notes — personal notes (users can CRUD their notes; superuser can see all)
- leave — employee leave management (employee, staff (HR), superuser roles)

## Quickstart

1. Create and activate a virtualenv
2. Install requirements:
   ```
   pip install -r requirements.txt
   ```
3. Make migrations and migrate:
   ```
   python manage.py makemigrations
   python manage.py migrate
   ```
4. Create users:
   ```
   python manage.py createsuperuser
   # then in shell create two regular users:
   python manage.py shell
   from django.contrib.auth.models import User
   User.objects.create_user('alice', password='pass123')   # regular employee
   User.objects.create_user('bob', password='pass123', is_staff=True)  # HR
   quit()
   ```
5. Load fixtures (optional):
   ```
   python manage.py loaddata notes/fixtures/notes.json
   python manage.py loaddata leave/fixtures/leave.json
   ```
6. Run:
   ```
   python manage.py runserver
   ```

Login at `/login/` (alice, bob, admin). Notes are at `/notes/`. Leave at `/leave/`.
