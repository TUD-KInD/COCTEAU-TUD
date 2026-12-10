# Bring other packages onto the path
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import unittest
from controllers import root
from models.model import db
from flask import Flask


class BasicTest(unittest.TestCase):
    """The basic test class for others to inherit.

    This replaces the abandoned Flask-Testing TestCase, which is incompatible
    with Flask 2.3+ (it relied on the removed _request_ctx_stack). An application
    context is pushed around each test so that db.create_all/drop_all and the
    test client work without each test managing the context itself.
    """

    def create_app(self):
        app = Flask(__name__)
        app.register_blueprint(root.bp)
        app.config.from_object("config.config.TestingConfig")
        db.init_app(app)
        return app

    def run(self, result=None):
        # Build the app and push an app context for the duration of the test,
        # mirroring Flask-Testing's _pre_setup / _post_teardown behavior.
        self.app = self.create_app()
        self.client = self.app.test_client()
        ctx = self.app.app_context()
        ctx.push()
        try:
            super().run(result)
        finally:
            ctx.pop()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        db.session.close()
