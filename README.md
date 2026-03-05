# Work & Coffee

A Flask-based REST API for managing cafes and wifi spots, integrated
with a PostgreSQL database and fully containerized with Docker.

Work & Coffee is a simple platform where users can discover cafés with
reliable Wi-Fi --- perfect for remote work, studying, or digital
nomads.\
The project is designed to be **extensible**, meaning developers can
easily expand it with new features like ratings, comments, maps, or
search filters.

---

# Screenshots

### Home Page

![Home](screenshots/Screenshot_0.png)

### Cafeteria Details

![Details](screenshots/Screenshot_1.png)

### Add New Cafeteria

![Add](screenshots/Screenshot_2.png)

---

# Features

- Discover cafés with good Wi-Fi
- Add new cafeterias with descriptions and tags
- View detailed information about each place
- Store data in a PostgreSQL database
- Fully containerized with Docker
- Database migrations with Flask-Migrate
- Clean and responsive UI
- Easy to extend and build upon

---

# Tech Stack

**Backend** - Python - Flask - SQLAlchemy - Flask-Migrate - Gunicorn

**Database** - PostgreSQL

**Infrastructure** - Docker - Docker Compose

**Frontend** - HTML - CSS - Jinja2 Templates

---

# How It Works

The application allows users to:

1.  Browse a list of cafeterias.
2.  View details about each café.
3.  Add new cafés with:
    - Name
    - Address
    - Description
    - Tags
    - Wi-Fi speed
    - Image

All data is stored in **PostgreSQL**, and the entire environment runs
inside **Docker containers**.

---

# Prerequisites

- Docker (v20.10+)
- Docker Compose (v2.0+)

## Quick Start

1.  **Clone the repository and navigate to the project folder:**

```bash
cd <project_path>
```

2.  **Make the run script executable (Linux/macOS)**

```bash
chmod +x run.sh
```

3.  Launch the entire environment:

```bash
./run.sh
```

4.  Access the application

```{=html}
<!-- -->
```

    The API will be available at http://localhost:8000.

---

# Manual Database Management

If you modify the database models in models.py, you need to handle
migrations:

1.  **Generate a new migration script**

```bash
docker compose exec web flask db migrate -m "<your_migration_message>"
```

2.  **Apply the changes to the database**

```bash
docker compose exec web flask db upgrade
```

---

# Project Structure

    .
    ├── screenshots             # Screenshots of the project
    │   ├── Screenshot_0.png    # Home page
    │   ├── Screenshot_1.png    # Cafeteria details
    │   └── Screenshot_2.png    # Add new cafeteria
    ├── scripts                 # Contains python scripts
    │   ├── Cafeterias.py       # Cafeterias Table class
    │   └── extentions.py       # Data used across other scripts
    ├── templates               # HTML templates
    │   ├── add_cafeteria.html  # Form for adding a new cafeteria
    │   ├── cafeteria.html      # Details about a cafeteria
    │   └── index.html          # Home page template
    ├── .dockerignore           # Dockerignore files list
    ├── .gitignore              # Git ignore files list
    ├── app.py                  # Main Flask application
    ├── docker-compose.yml      # Docker Compose configuration
    ├── Dockerfile              # Docker container configuration
    ├── README.md               # Project description
    ├── requirements.txt        # Python dependencies
    └── run.sh                  # Automation start project script

---

# Future Improvements

This project is intentionally simple so it can be expanded. Possible
improvements include:

- User accounts and authentication
- Rating and review system
- Map integration (Google Maps / OpenStreetMap)
- Search and filtering
- Favorite cafés
- API endpoints for mobile apps
- Image uploads instead of URLs
- Performance metrics for Wi-Fi

---

# Contributing

Contributions are welcome!

If you'd like to improve the project:

1.  Fork the repository
2.  Create a feature branch
3.  Commit your changes
4.  Open a Pull Request

---

# License

This project is open-source and available under the **MIT License**.

---

# Author

If you like the project, consider giving it a ⭐ on GitHub.
