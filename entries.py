"""Список заявок: просмотр, изменение и удаление."""
from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from db import connect
from form import CHOICES, read_form

bp = Blueprint("entries", __name__)


def find(entry_id):
    row = connect().execute("SELECT * FROM requests WHERE id = ?", (entry_id,)).fetchone()
    if row is None:
        abort(404)
    return row


@bp.get("/list")
def show_all():
    rows = connect().execute("SELECT * FROM requests ORDER BY id DESC").fetchall()
    return render_template("list.html", rows=rows)


@bp.get("/<int:entry_id>")
def show(entry_id):
    return render_template("show.html", row=find(entry_id))


@bp.route("/<int:entry_id>/edit", methods=["GET", "POST"])
def edit(entry_id):
    data, errors = dict(find(entry_id)), []
    if request.method == "POST":
        data, errors = read_form()
        if not errors:
            db = connect()
            db.execute("UPDATE requests SET author = :author, room = :room, device = :device,"
                       " priority = :priority, status = :status, description = :description"
                       " WHERE id = :id", {**data, "id": entry_id})
            db.commit()
            flash("Изменения сохранены")
            return redirect(url_for("entries.show", entry_id=entry_id))
    return render_template("form.html", title=f"Заявка № {entry_id}", data=data, errors=errors,
                           choices=CHOICES)


@bp.post("/<int:entry_id>/delete")
def delete(entry_id):
    find(entry_id)
    db = connect()
    db.execute("DELETE FROM requests WHERE id = ?", (entry_id,))
    db.commit()
    flash("Заявка удалена")
    return redirect(url_for("entries.show_all"))
