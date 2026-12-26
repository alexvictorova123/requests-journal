# Журнал заявок на обслуживание техники

Веб-приложение на Flask. Самостоятельные работы 2-5 по дисциплине «Управление
информационно-технологической инфраструктурой и архитектурой».
Арабаджийска А. В., ИКМО-03-25.

## Запуск приложения

    python3 -m venv .venv && . .venv/bin/activate
    pip install -r requirements.txt
    python app.py                 # http://127.0.0.1:5000
    python -m unittest -v         # тесты

## Ветки

- `main`: проверенная версия;
- `feature/form`: форма заявки (первый студент);
- `feature/list`: список, просмотр, изменение и удаление (второй студент).

## Развёртывание

Стенд описан в папке `stand`: контейнер `server` играет роль сервера с SSH,
рядом работает Jenkins. Нужен Docker с модулем Compose.

    sh stand/up.sh

Работа 3, доставка кода на сервер и запуск службы:

    cd ansible
    ansible-playbook -i inventory/local.ini deploy.yml --private-key ../stand/keys/id_ed25519

Приложение откроется на http://127.0.0.1:8088.
