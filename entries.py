"""Список заявок: просмотр и удаление."""
from flask import Blueprint, abort, flash, redirect, render_template, url_for

from db import connect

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


@bp.post("/<int:entry_id>/delete")
def delete(entry_id):
    find(entry_id)
    db = connect()
    db.execute("DELETE FROM requests WHERE id = ?", (entry_id,))
    db.commit()
    flash("Заявка удалена")
    return redirect(url_for("entries.show_all"))
