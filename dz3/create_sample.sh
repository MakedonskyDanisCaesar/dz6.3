#!/bin/bash
# Convenience script to initialize the project locally
python -m venv env
source env/bin/activate
pip install -r requirements.txt
python manage.py migrate
echo "Now create a superuser with: python manage.py createsuperuser"
