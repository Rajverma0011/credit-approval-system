\# Credit Approval System (Backend)



A Dockerized Django backend for a credit approval system with background processing using Celery and Redis.



\## Tech Stack

\- Django, Django REST Framework

\- PostgreSQL

\- Celery + Redis

\- Docker \& Docker Compose



\## Features

\- Customer registration with approved credit limit

\- Loan eligibility check based on credit score

\- Dynamic interest rate calculation

\- Loan creation and viewing APIs

\- Background Excel ingestion using Celery



\## Run Project

docker-compose up -d



\## Run Celery Worker

docker-compose exec web celery -A credit\_system worker -l info



\## Load Excel Data

docker-compose exec web python manage.py shell

from customers.tasks import load\_excel\_data

load\_excel\_data.delay()



