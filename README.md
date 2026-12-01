# Projetu Website Portofóliu Pessoál (Python Django + MySQL)

Website portofóliu ho Home, About Me, Education, Skills, Projects, Experience no Contact.
Admin dashboard ho login atu jere konteúdu, troka foto no haree mensajen husi visitante.

## Rekizitu
- XAMPP ho **MySQL Running** (Apache la presiza)
- Python **3.12 ka 3.13** (rekomenda). Python 3.14 mós lao tanba iha patch iha `portfolio/apps.py`.

## Jalan lais (Windows)
1. Hahú **MySQL** iha XAMPP Control Panel.
2. Extrai zip, klik rua **`setup.bat`**. Ida ne'e halo hotu-hotu:
   venv, instala pakote, import `db_portfolio.sql`, `migrate`, kria admin, no hahú servidór.
3. Depois ne'e, bainhira atu lao fali: klik rua **`run.bat`**.

Website: http://127.0.0.1:8000/
Admin: http://127.0.0.1:8000/admin/

## Login admin
- Username: **admin**
- Password: **admin12345**

Troka password: tama iha admin → **CHANGE PASSWORD** (iha leten-direita).
Troka username / kria admin foun: Admin → **Users**, ka CMD:
```
python manage.py setup_admin --username naranfoun --password passwordfoun
python manage.py changepassword admin
```

## Troka foto no konteúdu
Admin → **Profile** → Change: troka foto perfil, naran, email, telefone, link GitHub/LinkedIn, upload CV (PDF).
Admin → **Projects**: foto projetu. **Education**, **Skills**, **Experience**: adisiona, edita, hamoos.
Admin → **Contact messages**: haree mensajen visitante (bele marka "lee ona").

## Komando manuál (se la uza setup.bat)
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
"C:\xampp\mysql\bin\mysql.exe" -u root < db_portfolio.sql
python manage.py migrate --fake-initial
python manage.py setup_admin
python manage.py runserver
```
Se la import SQL: kria database mamuk `db_portfolio` iha phpMyAdmin, lao `python manage.py migrate`,
`python manage.py setup_admin` no (opsionál) `python manage.py seed_data`.

## Database
- Naran: **db_portfolio** | User: `root` | Password: mamuk (default XAMPP) | Host `127.0.0.1` | Port `3306`
- Troka iha `config/settings.py` (DATABASES) ka variável environment `DB_NAME`, `DB_USER`, `DB_PASSWORD`.
- Tabela husi ita: `portfolio_profile`, `portfolio_education`, `portfolio_skill`, `portfolio_project`,
  `portfolio_experience`, `portfolio_contactmessage`. Tabela sistema Django (`auth_user`, `django_session`, ...) kria husi `migrate`.
- Backup database kompletu ho dadus hotu (ba profesór):
```
C:\xampp\mysql\bin\mysqldump.exe -u root --routines db_portfolio > db_portfolio_backup.sql
```

## Erru komún
| Erru | Solusaun |
|------|----------|
| `Table ... doesn't exist` | Import `db_portfolio.sql`, depois `python manage.py migrate --fake-initial` |
| `Can't connect to MySQL (2003)` | Hahú MySQL iha XAMPP |
| `Access denied for user root` | Hatama password MySQL iha `settings.py` |
| `Unknown column 'github_url'` | Import fali `db_portfolio.sql` versaun foun ne'e |
| `No module named django` | Aktiva venv no `pip install -r requirements.txt` |
| `can't open file manage.py` | `cd` ba folder ne'ebé iha `manage.py` |

## Estrutura
```
projetu_portfolio/
  manage.py  requirements.txt  db_portfolio.sql  setup.bat  run.bat  README.md
  config/      settings, urls, wsgi, asgi
  portfolio/   models, views, forms, admin, apps, migrations, management/commands (seed_data, setup_admin)
  templates/   base, index, 404, 500, admin/ (login no base_site)
  static/      css/style.css, css/admin_custom.css, js/main.js
  media/       profile/ (foto), projects/ (foto projetu), cv/
```
