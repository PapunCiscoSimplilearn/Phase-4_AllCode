# NetPulse Django Backend and Admin

This is an independent Django project for managing network devices. It uses its own local SQLite database and Django's built-in administration interface; it does not connect to any other NetPulse application or database.

## Setup

Run the following commands from this directory, which contains `manage.py`. Python 3.12 is known to work.

Windows PowerShell:

```powershell
py --version
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If PowerShell blocks activation, use `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned` in that PowerShell session, then retry activation.

Linux/macOS:

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

The virtual environment, local SQLite database, Python cache files, and `.env` are excluded by `.gitignore`. The generated Django settings are for local development only, not production.

## Migrations and checks

Models describe the database structure; migrations record changes to it. Run:

```bash
python manage.py check
python manage.py makemigrations
python manage.py migrate
python manage.py makemigrations --check --dry-run
python manage.py showmigrations devices
python manage.py test devices
```

After changing a model, run `makemigrations` to generate a migration and `migrate` to apply it. Commit the migration files with the model changes; do not commit the SQLite database.

## Seed devices

After applying migrations, run the command twice to verify it is idempotent:

```bash
python manage.py seed_devices
python manage.py seed_devices
```

The command defines 15 devices: five each of Router, Switch, and Server, across Chennai, Bengaluru, Hyderabad, Coimbatore, and Mumbai. On an empty database, the first run creates 15 devices and the dashboard shows 15 total, 11 online, 4 offline, and 5 locations; the second run creates 0. Each run reports created, existing seed-ID, and current total counts.

The command uses `get_or_create` with `device_id`, so an existing record with a matching ID is left unchanged, even if its other fields differ. Other existing records are also preserved. Totals and distributions reflect the actual database, so they can differ from the fresh-database figures when learner records already exist.

## Django ORM

The ORM lets Python code query the database through the `Device` model. Start the Django shell with `python manage.py shell`:

```python
from devices.models import Device

Device.objects.all()
Device.objects.count()
Device.objects.filter(status=Device.Status.ONLINE)
Device.objects.filter(device_type=Device.DeviceType.ROUTER)
Device.objects.filter(location='Chennai')
Device.objects.filter(device_name__icontains='core')
Device.objects.order_by('device_id')
```

The ORM translates these Python expressions into SQL queries for SQLite: `all()` builds a `SELECT`, `count()` uses `COUNT`, and `filter(...)` adds `WHERE` conditions. `icontains` is a case-insensitive substring lookup. QuerySets such as `all()` and `filter()` are lazy and execute when evaluated; `count()` executes a count query immediately. To inspect a QuerySet's SQL, use `print(Device.objects.filter(location='Chennai').query)`.

`device_id` is unique, and new devices default to `Online`. Device type and status are selected from the model's choices. Django Admin validates form inputs, including the IP address.

## Django Admin

Create your own administrator interactively:

```bash
python manage.py createsuperuser
```

Enter your chosen username, email if prompted, and password directly in the terminal. Do not share or commit credentials. Then start the development server:

```bash
python manage.py runserver 127.0.0.1:8085
```

Open http://127.0.0.1:8085/admin/ and sign in. Under Devices, use Add to create a device and Change to view, edit, or delete existing devices. The device list supports search by ID, name, or IP address and filters by type and status. Any records you add are stored in this project's `db.sqlite3`.

## Dashboard and inventory

Visit http://127.0.0.1:8085/ for the overview or http://127.0.0.1:8085/devices/ for the inventory. Search by name, ID, IP address, or location, and combine search with type and status filters. Apply filters with the form or select Clear to remove them. Add device opens the existing Django Admin creation page and requires an administrator login.

The Django MTV request flow is: browser -> URL -> view -> model/ORM -> SQLite -> template -> browser. A URL routes the request to a view; the view uses the Device model and ORM to read SQLite, then passes the results to a template. Django renders the template as HTML and sends it back to the browser. The dashboard and inventory only read data; device changes are made in Django Admin.

## Evidence checklist

- Capture Django Admin's Devices section showing Add and Change, and the device list showing search and type/status filters. Sign in with your own superuser; never include passwords in screenshots.
- Capture the dashboard counts. On a previously empty database, they are 15 / 11 / 4 / 5; otherwise document the actual counts and any pre-existing records or matching IDs.
- Capture inventory search results and combined type/status filter results, and show that Add device opens the admin creation page after login.
- Capture the outputs from both seed runs, `python manage.py check`, and `python manage.py test`. The second seed run should report zero created.