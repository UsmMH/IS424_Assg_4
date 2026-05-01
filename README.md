# IS424 - Assignment 4: Django Tax Calculator

A simple Django web application with three views that calculate and display tax information.

## Views

| URL | Description |
|-----|-------------|
| `/` | Home page |
| `/taxrate` | Displays the current tax rate |
| `/<number>` | Calculates the total price after applying tax |

## Setup & Run

1. Make sure Python and Django are installed:
   ```bash
   pip install django
   ```

2. Run the development server:
   ```bash
   python manage.py runserver
   ```

3. Open your browser and go to `http://127.0.0.1:8000/`
