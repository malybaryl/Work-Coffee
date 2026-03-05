#!/bin/bash

set -e

echo "Starting Docker environment..."
docker compose up -d

echo "Waiting for database to be ready..."
sleep 3

if [ ! -d "migrations" ]; then
    echo "init: Creating migrations folder..."
    docker compose exec web flask db init
    echo "migrate: Generating initial migration..."
    docker compose exec web flask db migrate -m "Initial migration"
    echo "upgrade: Applying migrations to the database..."
    docker compose exec web flask db upgrade
else
    echo "upgrade: Database folder exists. Applying any pending migrations..."
    docker compose exec web flask db upgrade
fi

echo "Environment is up and running!"
echo "URL: http://localhost:8000"