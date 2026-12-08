FROM python:3.12-slim

# Забороняємо створення .pyc файлів і одразу виводимо логи в консоль
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Спочатку копіюємо та ставимо залежності, щоб Docker кешував цей шар
COPY Requirements.txt .
RUN pip install --no-cache-dir -r Requirements.txt

# Копіюємо код додатку та тести
COPY app ./app
COPY tests ./tests

# Запускаємо pytest при старті контейнера
CMD ["pytest", "-v"]