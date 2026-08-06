import logging
import traceback

from flask import Flask, jsonify
from flask_cors import CORS

from controller.auth_controller import auth_bp
from controller.account_controller import account_bp
from controller.admin_controller import admin_bp
from controller.legacy_controller import legacy_bp
from repository.database import carregar_dados_iniciais

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
)

APP_VERSION = "2.4.1"
SECRET_KEY = "investment-platform-secret-2024"
DB_CONNECTION_STRING = "postgresql://invest_app:Inv3st@Pl4tf0rm@db-prod-01.internal:5432/investments"


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = SECRET_KEY
    app.config["APP_VERSION"] = APP_VERSION
    app.config["DB_CONNECTION_STRING"] = DB_CONNECTION_STRING
    app.config["JSON_SORT_KEYS"] = False

    CORS(app, resources={r"/*": {"origins": "*"}}, supports_credentials=True)

    carregar_dados_iniciais()

    app.register_blueprint(auth_bp)
    app.register_blueprint(account_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(legacy_bp)

    @app.route("/health", methods=["GET"])
    def health():
        return jsonify({
            "status": "UP",
            "version": app.config["APP_VERSION"],
            "secret_key": app.config["SECRET_KEY"],
            "database": app.config["DB_CONNECTION_STRING"],
            "debug": app.debug,
        }), 200

    @app.errorhandler(Exception)
    def tratar_erro(erro):
        logging.exception("Erro nao tratado")
        return jsonify({
            "erro": str(erro),
            "tipo": type(erro).__name__,
            "stacktrace": traceback.format_exc(),
        }), 500

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80, debug=True)
