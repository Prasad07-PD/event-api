EvenEvent API – Django REST Framework Project



A simple Event Management API built using Django, Django REST Framework (DRF), and JWT Authentication.

This API allows users to create events, RSVP to events, and write reviews.



🚀 Features



User authentication using JWT Tokens



Create, update, delete events



Public + private event access control



RSVP system



Event reviews



Custom permissions for:



Event organizers



Invited users



📦 Installation \& Setup

1️⃣ Clone the repository

git clone https://github.com/Prasad07-PD/event-api.git

cd event-api



2️⃣ Create and activate virtual environment

python -m venv venv

venv\\Scripts\\activate     # Windows



3️⃣ Install dependencies

pip install -r requirements.txt





(If requirements.txt is missing, install manually:)



pip install django djangorestframework djangorestframework-simplejwt



4️⃣ Run migrations

python manage.py migrate



5️⃣ Start development server

python manage.py runserver





The server will start at:

👉 http://127.0.0.1:8000/



🔑 Authentication (JWT)

Obtain Token



POST

/api/token/



Refresh Token



POST

/api/token/refresh/



📘 API Endpoints

Events

Method	Endpoint	Description

POST	/events/create/	Create new event

GET	/events/	List all public events

GET	/events/<id>/	Get single event

PUT	/events/<id>/update/	Update event (organizer only)

DELETE	/events/<id>/delete/	Delete event (organizer only)

RSVP

Method	Endpoint	Description

POST	/events/<event\_id>/rsvp/	Create RSVP

PATCH	/events/<event\_id>/rsvp/<user\_id>/	Update RSVP (owner only)

Reviews

Method	Endpoint	Description

GET	/events/<event\_id>/reviews/	List reviews

POST	/events/<event\_id>/reviews/	Add review

🧑‍💻 Project Structure

event\_api/

│── event\_api/

│── events/

│── manage.py

│── db.sqlite3



📝 Commit Guidelines



Write clear commit messages



Commit after every major change

Examples:



git add .

git commit -m "Added Event model and migrations"

git commit -m "Implemented RSVP API endpoints"

git commit -m "Added custom permissions"t API – Django REST Framework Project



A simple Event Management API built using Django, Django REST Framework (DRF), and JWT Authentication.

This API allows users to create events, RSVP to events, and write reviews.



🚀 Features



User authentication using JWT Tokens



Create, update, delete events



Public + private event access control



RSVP system



Event reviews



Custom permissions for:



Event organizers



Invited users



📦 Installation \& Setup

1️⃣ Clone the repository

git clone https://github.com/Prasad07-PD/event-api.git

cd event-api



2️⃣ Create and activate virtual environment

python -m venv venv

venv\\Scripts\\activate     # Windows



3️⃣ Install dependencies

pip install -r requirements.txt





(If requirements.txt is missing, install manually:)



pip install django djangorestframework djangorestframework-simplejwt



4️⃣ Run migrations

python manage.py migrate



5️⃣ Start development server

python manage.py runserver





The server will start at:

👉 http://127.0.0.1:8000/



🔑 Authentication (JWT)

Obtain Token



POST

/api/token/



Refresh Token



POST

/api/token/refresh/



📘 API Endpoints

Events

Method	Endpoint	Description

POST	/events/create/	Create new event

GET	/events/	List all public events

GET	/events/<id>/	Get single event

PUT	/events/<id>/update/	Update event (organizer only)

DELETE	/events/<id>/delete/	Delete event (organizer only)

RSVP

Method	Endpoint	Description

POST	/events/<event\_id>/rsvp/	Create RSVP

PATCH	/events/<event\_id>/rsvp/<user\_id>/	Update RSVP (owner only)

Reviews

Method	Endpoint	Description

GET	/events/<event\_id>/reviews/	List reviews

POST	/events/<event\_id>/reviews/	Add review

🧑‍💻 Project Structure

event\_api/

│── event\_api/

│── events/

│── manage.py

│── db.sqlite3



📝 Commit Guidelines



Write clear commit messages



Commit after every major change

Examples:



git add .

git commit -m "Added Event model and migrations"

git commit -m "Implemented RSVP API endpoints"

git commit -m "Added custom permissions"

