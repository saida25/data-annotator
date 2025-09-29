```markdown
# 🖼️ Data Annotator (Django + DRF)

A lightweight **image annotation tool** built with **Python, Django, Django REST Framework, and Vanilla JS**.  
It allows you to upload images, create labels, draw bounding boxes on images, and export the annotations for use in machine learning projects (YOLO/COCO style datasets).

---

## 🚀 Features
- Upload images and manage datasets.
- Create and manage annotation labels (with custom colors).
- Draw **bounding boxes** on images using a simple canvas tool.
- Save annotations as **normalized coordinates (0–1)** in the database.
- Export all annotations to **CSV** via a management command.
- Django Admin for quick image/label management.
- REST API endpoints for datasets, images, labels, and annotations.

---

## 🛠️ Tech Stack
- **Backend**: Django, Django REST Framework
- **Frontend**: Django templates + Vanilla JavaScript + HTML5 Canvas
- **Database**: SQLite (default, can switch to PostgreSQL/MySQL)
- **Auth**: Django’s built-in user system
- **Other libs**: Pillow, django-cors-headers

---

## 📂 Project Structure
```

data-annotator/
│
├── annotations/             # Main app
│   ├── migrations/
│   ├── management/commands/ # Export to CSV
│   ├── models.py            # Dataset, Image, Label, Annotation
│   ├── serializers.py       # DRF serializers
│   ├── views.py             # API + annotate page view
│   ├── urls.py              # App-specific routes
│   ├── admin.py             # Django admin registration
│   └── templates/annotations/
│       └── annotate.html     # Annotation page (canvas UI)
│
├── data_annotator/          # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── media/                   # Uploaded images (ignored by git)
├── requirements.txt
├── db.sqlite3               # Local dev DB
├── manage.py
└── README.md

````

---

## ⚙️ Installation & Setup

### 1. Clone repo & create virtual environment
```bash
git clone https://github.com/saida25/data-annotator.git
cd data-annotator

python -m venv venv
# activate venv
source venv/bin/activate   # Linux/macOS
# venv\Scripts\activate    # Windows (PowerShell)
````

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Apply migrations & create admin user

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

### 4. Run development server

```bash
python manage.py runserver
```

Visit:

* **Admin** → [http://127.0.0.1:8000/admin](http://127.0.0.1:8000/admin)
* **Annotate page** → [http://127.0.0.1:8000/annotate/1/](http://127.0.0.1:8000/annotate/1/) (replace `1` with your image ID)

---

## 🖌️ Usage

1. **Log into Admin** (`/admin`):

   * Create Labels (e.g., "cat", "dog").
   * Upload Images into a Dataset.
2. Open **Annotate page** (`/annotate/<image_id>/`).

   * Draw bounding boxes with your mouse.
   * Select a label and save.
   * Boxes are stored with normalized coordinates.
3. **Export annotations**:

   ```bash
   python manage.py export_annotations annotations.csv
   ```

   The CSV file contains:

   ```
   image_filename,label,x,y,width,height
   image1.jpg,cat,0.12,0.25,0.32,0.44
   ```

---

## 🔗 API Endpoints (REST)

Available under `/api/`:

* `/api/datasets/`
* `/api/images/`
* `/api/labels/`
* `/api/annotations/`

Supports full CRUD operations (GET, POST, PUT, DELETE).

---

## 📦 Example Workflow

1. Upload 10 images via `/admin`.
2. Add labels: `Car`, `Person`, `Traffic Light`.
3. Annotate each image via `/annotate/<id>/`.
4. Export dataset:

   ```bash
   python manage.py export_annotations coco.csv
   ```
5. Train your ML model with the exported data.

---

## 🧑‍💻 Development in VS Code

* Install extensions:

  * **Python**
  * **Django**
  * **Pylance**
  * **GitLens**
* Recommended launch config (`.vscode/launch.json`):

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Django Server",
      "type": "python",
      "request": "launch",
      "program": "${workspaceFolder}/manage.py",
      "args": ["runserver", "8000"],
      "django": true
    }
  ]
}
```

---

## 🐙 GitHub Workflow

Initialize git, commit, and push:

```bash
git init
git add .
git commit -m "Initial commit - data annotator project"
git branch -M main
git remote add origin https://github.com/<your-username>/data-annotator.git
git push -u origin main
```

`.gitignore` should include:

```
venv/
__pycache__/
*.pyc
db.sqlite3
media/
.env
```

---

## 🌟 Roadmap

* [ ] Add polygon & segmentation support.
* [ ] Display existing annotations for editing.
* [ ] Export to **COCO JSON** and **YOLO TXT** formats.
* [ ] Add JWT authentication for multi-user projects.
* [ ] Dockerize for deployment.
* [ ] React/Next.js frontend for better UX.

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repo
2. Create a feature branch (`git checkout -b feature-x`)
3. Commit your changes
4. Push and open a Pull Request

---

## 📜 License

MIT License – free to use and modify.

