"""Routes for creating and managing in-memory tasks."""

from flask import Blueprint, abort, current_app, jsonify, redirect, render_template, request, url_for


main = Blueprint("main", __name__)


@main.get("/")
def index():
	"""Render the task list and creation form."""
	return render_template("index.html", tasks=current_app.extensions["tasks"])


@main.post("/tasks")
def create_task():
	"""Add a task when a non-empty title is submitted."""
	title = request.form.get("title", "").strip()
	if title:
		task_id = current_app.extensions["next_task_id"]
		current_app.extensions["tasks"].append(
			{"id": task_id, "title": title, "completed": False}
		)
		current_app.extensions["next_task_id"] = task_id + 1
	return redirect(url_for("main.index"))


@main.post("/tasks/<int:task_id>/complete")
def complete_task(task_id):
	"""Mark a task as complete."""
	task = _find_task(task_id)
	task["completed"] = True
	return redirect(url_for("main.index"))


@main.post("/tasks/<int:task_id>/delete")
def delete_task(task_id):
	"""Remove a task from the in-memory list."""
	tasks = current_app.extensions["tasks"]
	task = _find_task(task_id)
	tasks.remove(task)
	return redirect(url_for("main.index"))


@main.get("/health")
def health():
	"""Return a JSON health status for monitoring and tests."""
	return jsonify(status="ok")


def _find_task(task_id):
	"""Return a task by ID, or a 404 response if it does not exist."""
	for task in current_app.extensions["tasks"]:
		if task["id"] == task_id:
			return task
	abort(404)
