# octagon-example



## Быстрый старт

```bash
# 1. Установка
source venv/bin/activate
pip install -r requirements.txt

# 2. База данных
sudo -u postgres psql -c "CREATE USER octagon WITH PASSWORD '12345'; ALTER USER octagon CREATEDB; CREATE DATABASE bookdb OWNER octagon;"

# 3. Запуск
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000