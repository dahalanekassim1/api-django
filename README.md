# api-django

API REST de gestion de livres développée avec **Django** et **Django REST Framework**, connectée à **MySQL**.

## Stack technique
- Python 3.x
- Django & Django REST Framework (DRF)
- Base de données : MySQL / MariaDB (`mysqlclient`)

## Fonctionnalités prévues
- Opérations CRUD sur les livres (création, consultation, modification, suppression)
- Sérialisation et validation des données via DRF
- Recherche et filtrage des livres par titre, auteur et disponibilité

## Installation
```bash
git clone [https://github.com/dahalanekassim1/api-django.git](https://github.com/dahalanekassim1/api-django.git)
cd api-django
python -m venv .venv
source .venv/bin/activate   # Windows : .venv\Scripts\activate
pip install -r requirements.txt
