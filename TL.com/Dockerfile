FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /code

# Copy project sources into image
COPY . /code/

# Upgrade pip and install the project (reads TL.com/pyproject.toml)
RUN python -m pip install --upgrade pip setuptools wheel
RUN pip install --no-cache-dir .

EXPOSE 8000

# Run migrations then start Django development server listening on all interfaces.
# For production replace with gunicorn.
CMD ["sh", "-c", "python manage.py migrate --noinput && python manage.py runserver 0.0.0.0:8000"]


