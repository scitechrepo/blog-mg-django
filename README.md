
# Django Blog - Minimal Project

This is a minimal Django blog project with:
- A `Post` model (title, slug, body, created)
- List / detail / create / edit views and templates
- Admin registration and basic configuration

## Setup

1. Create a virtual environment:
   ````bash
   python3 -m venv venv
   source venv/bin/activate   # on Windows: venv\Scripts\activate
   ````

2. Install requirements:
   ````bash
   pip install -r requirements.txt
   ````

3. Apply migrations and create a superuser:
   ````bash
   python manage.py migrate
   python manage.py createsuperuser
   ````

4. Run the dev server:
   ````bash
   python manage.py runserver
   ````

Then open http://127.0.0.1:8000/ to see the blog.

Note: SECRET_KEY in `mysite/settings.py` is for development only. Replace it for production.
