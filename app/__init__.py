
import os

"""Flask application factory for the Task Manager."""

from flask import Flask

from .routes import main


def create_app(test_config=None):
	"""Create and configure a Task Manager application instance."""
	app = Flask(__name__)
	app.config.from_mapping(
    	SECRET_KEY="task-manager-dev",
    	APP_ENV=os.getenv("APP_ENV", "development")
)

	if test_config:
		app.config.update(test_config)

	# Keep state on the app instance so separate apps and tests stay isolated.
	app.extensions["tasks"] = []
	app.extensions["next_task_id"] = 1
	app.register_blueprint(main)
	return app
