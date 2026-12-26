#!/bin/sh
# Создаёт ключ SSH и пароль Jenkins при первом запуске, затем поднимает стенд
set -e
cd "$(dirname "$0")"
mkdir -p keys
[ -f keys/id_ed25519 ] || ssh-keygen -q -t ed25519 -N "" -C stand -f keys/id_ed25519
[ -f .env ] || echo "JENKINS_PASSWORD=$(openssl rand -hex 8)" > .env
docker compose up --detach --build
echo "Jenkins: http://127.0.0.1:8081, логин admin, пароль записан в stand/.env"
