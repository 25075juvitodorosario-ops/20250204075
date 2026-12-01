@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ==========================================================
echo  SETUP PROJETU PORTFOLIO  (kuandu uluk dahuluk de'it)
echo  Presiza: XAMPP MySQL "Running" no Python 3.12/3.13
echo ==========================================================

if not exist "C:\xampp\mysql\bin\mysql.exe" (
  echo [ERRU] La hetan C:\xampp\mysql\bin\mysql.exe. Edita setup.bat se XAMPP iha fatin seluk.
  pause
  exit /b 1
)

if not exist venv (
  echo [1/5] Kria virtual environment...
  py -3.12 -m venv venv 2>nul || py -3.13 -m venv venv 2>nul || py -m venv venv
)
call venv\Scripts\activate
python --version

echo [2/5] Instala pakote...
python -m pip install -r requirements.txt || goto :erru

echo [3/5] Import database db_portfolio.sql (hamoos no kria fali database)...
"C:\xampp\mysql\bin\mysql.exe" -u root < db_portfolio.sql || goto :erru

echo [4/5] Migrate (kria tabela sistema Django)...
python manage.py migrate --fake-initial || goto :erru

echo [5/5] Kria admin (username: admin  password: admin12345)...
python manage.py setup_admin || goto :erru

echo.
echo ==========================================================
echo  Remata! Loke: http://127.0.0.1:8000/   no   http://127.0.0.1:8000/admin/
echo ==========================================================
python manage.py runserver
exit /b 0

:erru
echo.
echo [ERRU] Haree mensajen iha leten. Haruka ba ajuda se presiza.
pause
exit /b 1
