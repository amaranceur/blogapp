# Blog API (Django REST Framework), Day 3

## Setup
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations blog
python manage.py migrate
python manage.py runserver
```

## Endpoints (base: http://127.0.0.1:8000/api)
| Operation | Method | URL | Success |
|---|---|---|---|
| List | GET | /posts/ | 200 |
| Create | POST | /posts/ | 201 |
| Retrieve | GET | /posts/<id>/ | 200 |
| Full update | PUT | /posts/<id>/ | 200 |
| Partial update | PATCH | /posts/<id>/ | 200 |
| Delete | DELETE | /posts/<id>/ | 204 |

## Tests
```bash
python manage.py test
```
Postman: import `Blog_API.postman_collection.json`.

## Git
```bash
git init
git add .
git commit -m "Initial Blog API"
git branch -M main
git remote add origin <repo-url>
git push -u origin main
```
