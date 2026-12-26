#!/bin/sh
# Разрешаем вход по открытому ключу стенда и передаём управление systemd
install -d -m 700 -o deploy -g deploy /home/deploy/.ssh
install -m 600 -o deploy -g deploy /keys/id_ed25519.pub /home/deploy/.ssh/authorized_keys
exec /sbin/init
