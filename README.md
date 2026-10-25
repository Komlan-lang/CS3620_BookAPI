# CS3620 BookAPI

## Description
A Django REST Framework API for retrieving book information, including names, categories, descriptions, ratings, and images.

## API Endpoints

To view the book data, run the Django server locally:

```bash
python manage.py runserver
```

Then open these endpoints in your browser:

- All Books: http://127.0.0.1:8000/BookAPI/
- Fantasy: http://127.0.0.1:8000/fantasy/
- Mystery: http://127.0.0.1:8000/mystery/
- Science Fiction: http://127.0.0.1:8000/science-fiction/
- Romance: http://127.0.0.1:8000/romance/
- Biography: http://127.0.0.1:8000/biography/
- History: http://127.0.0.1:8000/history/
- Self-Help: http://127.0.0.1:8000/self-help/
- Children's Books: http://127.0.0.1:8000/children/
- Horror: http://127.0.0.1:8000/horror/
- Classics: http://127.0.0.1:8000/classic/

**Note:** These links work on the computer running the Django server.
## Technologies
- Python
- Django
- Django REST Framework
- SQLite

## Run Locally
1. Install dependencies: `pip install django djangorestframework pillow`
2. Run migrations: `python manage.py migrate`
3. Start the server: `python manage.py runserver`
4. Open an API endpoint above in your browser.

## Author
Komlan
