Little Lemon Restaurant API
===========================

Backend: Django + Django REST Framework + Token Authentication.

Setup
-----
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver

Authentication
--------------
Obtain a token:
POST /api-token-auth/
  body: {"username": "<user>", "password": "<password>"}
Use the header: Authorization: Token <token>

API paths to test
-----------------
GET    /api/menu/            list menu items
POST   /api/menu/            create a menu item
GET    /api/menu/<id>/       retrieve one menu item
PUT    /api/menu/<id>/       update a menu item
DELETE /api/menu/<id>/       delete a menu item
GET    /api/bookings/        list bookings
POST   /api/bookings/        create a booking
GET    /api/bookings/<id>/   retrieve a booking
PUT    /api/bookings/<id>/   update a booking
DELETE /api/bookings/<id>/   delete a booking

Web pages
---------
/          home
/about/    about
/menu/     menu page

Tests
-----
python manage.py test
