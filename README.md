# Wallyra - Original Photography and Wallpaper Download Website

A professional, responsive wallpaper download website built with Django 5.2, featuring original photography by HarshClicks.

## Features

- High-quality original photography wallpapers
- Free downloads without registration
- Advanced search and filtering
- Category-based browsing
- Responsive dark theme design
- SEO-friendly URLs and metadata
- Google AdSense ready
- Analytics dashboard
- Photography blog

## Tech Stack

- **Backend**: Python 3.13, Django 5.2 LTS
- **Frontend**: HTML5, CSS3, JavaScript ES6+, Bootstrap 5, HTMX
- **Database**: SQLite (development), MySQL/MariaDB (production)
- **Image Processing**: Pillow (deferred due to Python 3.14 compatibility)
- **Deployment**: Gunicorn, WhiteNoise
- **Analytics**: Chart.js

## Project Structure

```
WALLYRA/
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── harshclicks/           # Main project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── wallpaperapp/          # Wallpaper management
├── accountsapp/           # User authentication
├── analyticsapp/          # Analytics and statistics
├── blogapp/               # Photography blog
├── coreapp/               # Core functionality
├── templates/             # HTML templates
├── static/                # CSS, JS, images
└── media/                 # Uploaded images
```

## Installation

### 1. Create Python Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Database

- Install XAMPP with MySQL/MariaDB
- Start Apache and MySQL services
- Open phpMyAdmin and create database: `wallyra_db`
- Copy `.env.example` to `.env` and configure database credentials

### 4. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser

```bash
python manage.py createsuperuser
```

### 6. Run Development Server

```bash
python manage.py runserver
```

Visit http://127.0.0.1:8000/

## Admin Panel

Access the admin panel at http://127.0.0.1:8000/admin/

## Development Phases

1. ✅ Project setup and database configuration
2. ✅ Database models and Django admin panel
3. ✅ Base template, homepage and responsive website design
4. ✅ Wallpaper gallery, categories, search and filters
5. ✅ Wallpaper details, previews and download system
6. ✅ Favourites, image optimization and advanced functionality
7. ✅ Photography blog and important website pages
8. ✅ Analytics dashboard and website settings
9. ✅ SEO and Google AdSense preparation
10. ✅ Security, testing and performance optimization
11. ✅ GitHub, production deployment and custom domain configuration
12. ✅ Website maintenance, backups and future updates

## Deployment

### Heroku Deployment

1. Install Heroku CLI and login
2. Create Heroku app: `heroku create wallyra`
3. Set environment variables:
   ```
   heroku config:set DJANGO_SETTINGS_MODULE=harshclicks.settings
   heroku config:set SECRET_KEY=your-secret-key
   heroku config:set DEBUG=False
   heroku config:set ALLOWED_HOSTS=wallyra.herokuapp.com,www.wallyra.com
   ```
4. Push to Heroku: `git push heroku main`
5. Run migrations: `heroku run python manage.py migrate`
6. Create superuser: `heroku run python manage.py createsuperuser`

### Custom Domain

1. Add custom domain in Heroku: `heroku domains:add www.wallyra.com`
2. Configure DNS records with your domain provider
3. Update ALLOWED_HOSTS in environment variables

## Maintenance

### Database Backups

```bash
# Backup SQLite database
cp db.sqlite3 backups/db_$(date +%Y%m%d).sqlite3

# Backup MySQL database
mysqldump -u root -p wallyra_db > backups/db_$(date +%Y%m%d).sql
```

### Media Backups

```bash
# Backup media files
tar -czf backups/media_$(date +%Y%m%d).tar.gz media/
```

### Update Dependencies

```bash
pip freeze > requirements.txt
```

## Important Notes

- **Pillow**: Currently deferred due to Python 3.14 compatibility. Install Python 3.12/3.13 or C build tools to enable image processing features.
- **MySQL**: Currently using SQLite for development. Configure MySQL in `.env` for production deployment.
- **Static Files**: Run `python manage.py collectstatic` before deployment.

## License

Copyright © 2024 HarshClicks. All rights reserved.
