"""Форма заявки: создание и проверка полей."""
from flask import Blueprint, flash, redirect, render_template, request, url_for

from db import FIELDS, connect

bp = Blueprint("form", __name__)

CHOICES = {
    "device": ["Компьютер", "Принтер", "Сеть", "Проектор", "Другое"],
    "priority": ["Низкий", "Обычный", "Высокий"],
    "status": ["Новая", "В работе", "Выполнена"],
}
LIMITS = {"author": 100, "room": 20, "description": 1000}


def read_form():
    """Возвращает введённые данные и список ошибок."""
    data = {field: request.form.get(field, "").strip() for field in FIELDS}
    errors = []
    for field, limit in LIMITS.items():
        if not data[field]:
            errors.append("Заполните все текстовые поля")
            break
        if len(data[field]) > limit:
            errors.append(f"Слишком длинное значение, не более {limit} символов")
    if any(data[field] not in values for field, values in CHOICES.items()):
        errors.append("Выберите значения из списков")
    return data, errors


@bp.route("/new", methods=["GET", "POST"])
def create():
    data, errors = {}, []
    if request.method == "POST":
        data, errors = read_form()
        if not errors:
            db = connect()
            db.execute("INSERT INTO requests (author, room, device, priority, status, description)"
                       " VALUES (:author, :room, :device, :priority, :status, :description)", data)
            db.commit()
            flash("Заявка сохранена")
            return redirect(url_for("index"))
    return render_template("form.html", title="Новая заявка", data=data, errors=errors,
                           choices=CHOICES)
