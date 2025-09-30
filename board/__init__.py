
from flask import Flask

def create_app():
    app = Flask(__name__)

    # benar → import, bukan inport
    from . import pages
    app.register_blueprint(pages.bp)

    return app
