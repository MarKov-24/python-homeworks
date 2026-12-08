# ДЗ 29.1 — Dockerizate everything

Додаток зберігає результати виконання у базу даних **PostgreSQL** за допомогою SQLAlchemy і покритий тестами на `pytest` (перевірка підключення, вставка, вибірка, оновлення та видалення записів).

---

## Покрокова інструкція запуску

Відкрийте термінал у PyCharm та перейдіть у папку проєкту:

```bash
cd lesson_29_1
```

### Крок 1. Створити мережу Docker
Окрема мережа дозволяє контейнеру з тестами звертатися до контейнера з базою даних за його іменем (`lesson29-postgres`):

```bash
docker network create lesson29-net
```

### Крок 2. Збудувати образ додатку
Збираємо образ на основі `Dockerfile` з поточної директорії:

```bash
docker build -t lesson29-app:latest .
```

### Крок 3. Запустити контейнер з PostgreSQL
Перевіряємо, чи є локальний образ `postgres:latest`, і докачуємо його, якщо образ відсутній (Docker також робить це автоматично під час `docker run`):

```bash
docker image inspect postgres:latest >/dev/null 2>&1 || docker pull postgres:latest
```

Запускаємо контейнер у створеній мережі та прокидаємо зовнішній порт `5433` на внутрішній `5432` (щоб уникнути конфліктів з іншими інстансами Postgres):

```bash
docker run -d \
  --name lesson29-postgres \
  --network lesson29-net \
  -e POSTGRES_USER=app_user \
  -e POSTGRES_PASSWORD=app_password \
  -e POSTGRES_DB=app_db \
  -p 5433:5432 \
  postgres:latest
```

Перевірити, що контейнер запущений:

```bash
docker ps
```

### Крок 4. Запустити тести у Docker-контейнері
Запускаємо контейнер із тестами в тій самій мережі `lesson29-net`. Усередині мережі Docker підключення до Postgres іде за іменем `lesson29-postgres` і портом `5432`:

```bash
docker run --rm \
  --name lesson29-tests \
  --network lesson29-net \
  -e POSTGRES_USER=app_user \
  -e POSTGRES_PASSWORD=app_password \
  -e POSTGRES_DB=app_db \
  -e POSTGRES_HOST=lesson29-postgres \
  -e POSTGRES_PORT=5432 \
  lesson29-app:latest
```

### Крок 5. Перевірити таблицю в базі даних
Переконуємося, що таблиця `execution_results` створена в базі:

```bash
docker exec -it lesson29-postgres psql -U app_user -d app_db -c "\dt"
```

---

## Очищення ресурсів (за потреби)

```bash
docker rm -f lesson29-postgres
docker rmi lesson29-app:latest
docker network rm lesson29-net
```