# Traffic Light — corp_portal (Django)

Краткая инструкция по запуску проекта локально и в контейнере.

## Используемые технологии
- Python 3.8+
- Django 4.0
- База данных sqlite3
- Twitter Bosttrap
- Docker & docker-compose

#
Файл настроек ожидает `.env` в корне `TL.com`.
#


# Запуск локально
1. Создайте и активируйте виртуальное окружение находясь в директории TL.com:

```bash
# Unix / macOS
python -m venv .venv
source .venv/bin/activate

# Windows (PowerShell)
python -m venv .venv
.venv\\Scripts\\Activate.ps1
```
 

2. Обновите pip и установите пакет (зависимости берутся из `TL.com/requirements.txt`):

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

3. Создайте файл окружения `TL.com/.env` и добавьте необходимые переменные:

```
DJANGO_SECRET_KEY=change_me
DJANGO_DEBUG=True
```

#### для создания SECRET_KEY можно использовать команду: 

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

4. Выполните миграции и наполнения БД департаментами и сотрудниками:

```bash
python manage.py migrate
python manage.py create_departments
python manage.py populate_employees
```

5. Запустите сервер: 
```bash
python manage.py runserver 
```

Теперь приложение будет доступно по `http://127.0.0.1:8000/`.



# Запуск через Docker
В репозитории есть `Dockerfile` и `docker-compose.yml`.

 - Быстрая сборка и запуск образа:

```bash
docker build -t tl-com .
docker run --rm -it --env-file .env tl-com sh -c "python manage.py migrate --noinput && python manage.py create_departments && python manage.py populate_employees"

docker run --rm -it -p 8000:8000 --env-file .env tl-com
```

- Предпочтительный способ при локальной разработке — `docker-compose`:

```bash
docker-compose up --build
```

## Заполнение базы данных после запуска контейнера

```bash
# откройте новый терминал и выполните:
docker-compose exec web python manage.py create_departments
docker-compose exec web python manage.py populate_employees
```

Сервис будет доступен по `http://localhost:8000`.

