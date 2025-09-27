# create project folder
mkdir data-annotator && cd data-annotator

# create venv
python -m venv venv
# linux/mac
source venv/bin/activate
# windows (PowerShell)
# venv\Scripts\Activate.ps1

# install packages
pip install django djangorestframework pillow django-cors-headers

# start django project & app
django-admin startproject data_annotator .
python manage.py startapp annotations

# create requirements file (optional)
pip freeze > requirements.txt
