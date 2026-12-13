# Programowanie Internetowe – Projekt Django (LAB 1 – LAB 4)

Kompletny projekt rozwijany w ramach laboratoriów z przedmiotu **Programowanie internetowe** (Akademia im. Jakuba z Paradyża, Wydział Techniczny).

Projekt obejmuje:
1. **`mainapp`** – ekran startowy (`/`) z kafelkami prowadzącymi do poszczególnych laboratoriów.
2. **`LAB1_hobby`** – aplikacja poświęcona fotografii realizująca wymagania **LAB 1**, **LAB 2** oraz **LAB 4**:
   - widoki i szablony z dziedziczeniem (`base.html`, `home.html`, `about.html`, `gallery.html`, `photo_detail.html`),
   - model `Photo` (6 pól, migracje, panel Django Admin, 6 rekordów w bazie `db.sqlite3`),
   - galeria z filtrowaniem wyróżnionych zdjęć (`?featured=1`), licznikami oraz dynamiczną stroną szczegółów (`/lab1/gallery/<id>/` z obsługą `404 Not Found`),
   - endpoint REST/JSON (`/api/items/` oraz `/lab1/api/items/`) pobierający rekordy z bazy przez ORM z obsługą filtrowania przez parametr URL (`?featured=true` / `?featured=false`) oraz interfejs JavaScript (`fetch()`, obsługa ładowania, pustej listy, błędów HTTP/sieciowych i bezpieczne aktualizowanie DOM przez `textContent`).
3. **`taskboard`** – aplikacja **LAB 3** (lista zadań z modelem `Task`, API JSON `/api/tasks/` i `/api/tasks/<id>/`, obsługą CSRF oraz dynamicznym frontendem JS).

---

## Struktura katalogów (`venv/` obok folderu z projektem)

Środowisko wirtualne `venv/` należy trzymać **obok** folderu `myproject/`, aby nie zaśmiecać kodu ani archiwów oddawanych na zajęciach:

```text
mojeZadania/
├── venv/                        # Środowisko wirtualne Pythona (poza folderem projektu)
├── .gitignore
├── README.md
├── requirements.txt
└── myproject/                   # Katalog główny projektu Django
    ├── manage.py
    ├── db.sqlite3               # Baza SQLite z przykładowymi danymi (6 zdjęć + zadania)
    ├── requirements.txt
    ├── templates/               # Wspólne szablony projektowe (BASE_DIR / 'templates')
    ├── myproject/               # Ustawienia i główny routing (settings.py, urls.py, wsgi.py, asgi.py)
    ├── mainapp/                 # Strona główna z kafelkami laboratoriów
    ├── LAB1_hobby/              # Aplikacja fotograficzna (LAB 1, LAB 2, LAB 4)
    │   ├── migrations/
    │   ├── static/LAB1_hobby/
    │   │   ├── api_gallery.js
    │   │   └── images/
    │   ├── templates/LAB1_hobby/
    │   │   ├── about.html
    │   │   ├── base.html
    │   │   ├── gallery.html
    │   │   ├── home.html
    │   │   └── photo_detail.html
    │   ├── admin.py
    │   ├── models.py
    │   ├── urls.py
    │   └── views.py
    └── taskboard/               # Tablica zadań (LAB 3)
        ├── migrations/
        ├── static/taskboard/app.js
        ├── templates/taskboard/index.html
        ├── admin.py
        ├── models.py
        └── views.py
```

---

## Instrukcja uruchomienia

1. Utwórz i aktywuj środowisko wirtualne obok katalogu `myproject/` (Python 3.12+):
   ```bash
   cd /home/franek/mojeZadania
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
2. Przejdź do folderu `myproject/`, wykonaj migracje i uruchom serwer deweloperski:
   ```bash
   cd myproject
   python manage.py migrate
   python manage.py runserver
   ```
3. Otwórz w przeglądarce adres `http://127.0.0.1:8000/`.
4. (Opcjonalnie) Aby zalogować się do panelu administratora (`/admin/`), utwórz własne konto superużytkownika:
   ```bash
   python manage.py createsuperuser
   ```

---

## Adresy URL w aplikacji

| Adres URL | Opis | Laboratorium |
| :--- | :--- | :--- |
| `/` | Strona główna z kafelkami wyboru laboratorium | LAB 1–4 |
| `/lab1/` | Strona główna hobby + sekcja pobierania danych z API przez `fetch()` | LAB 1 & LAB 4 |
| `/lab1/about/` | Podstrona „O hobby” | LAB 1 |
| `/lab1/gallery/` | Galeria zdjęć z bazy danych (`?featured=1` filtruje wyróżnione) | LAB 2 |
| `/lab1/gallery/<id>/` | Szczegóły wybranego zdjęcia (`404` dla nieistniejącego ID) | LAB 2 |
| `/api/items/` (oraz `/lab1/api/items/`) | Endpoint JSON z rekordami `Photo` (obsługuje `?featured=true/false`) | LAB 4 |
| `/taskboard/` | Interfejs aplikacji TaskBoard | LAB 3 |
| `/api/tasks/` oraz `/api/tasks/<id>/` | Endpointy JSON CRUD (`GET`, `POST`, `PATCH`, `DELETE`) dla zadań | LAB 3 |
| `/admin/` | Panel administracyjny Django | LAB 2–4 |

---

## Opis modeli danych

### `LAB1_hobby.models.Photo`
- `title` (`CharField`) – tytuł fotografii,
- `description` (`TextField`) – opis zdjęcia,
- `camera_model` (`CharField`, opcjonalne) – model aparatu lub obiektywu,
- `photo_date` (`DateField`) – data wykonania zdjęcia,
- `image_filename` (`CharField`, opcjonalne) – nazwa pliku graficznego w `LAB1_hobby/static/LAB1_hobby/images/`,
- `is_featured` (`BooleanField`) – czy zdjęcie jest wyróżnione.

### `taskboard.models.Task`
- `title` (`CharField`) – treść zadania,
- `completed` (`BooleanField`) – status ukończenia zadania,
- `created_at` (`DateTimeField`) – data i czas utworzenia rekordu.
