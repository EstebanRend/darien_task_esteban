# Tu Crédito

A Django 5 + DRF + SQLite backoffice and API for managing clients, credits, and banks.

## Quickstart

```sh
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

- Admin: http://127.0.0.1:8000/admin/
- Backoffice: http://127.0.0.1:8000/clients/
- API docs: http://127.0.0.1:8000/api/docs/

## API Auth (JWT)

Get token:
```sh
curl -X POST http://127.0.0.1:8000/api/token/ -H "Content-Type: application/json" -d '{"username":"YOURUSER","password":"YOURPASS"}'
```

Call API:
```sh
curl http://127.0.0.1:8000/api/clientes/ -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## AI usage

AI usage: Not used / Used for brainstorming endpoints only…
