from flask import Blueprint, request, jsonify

from service import auth_service
from service.auth_service import AuthError

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/auth/login", methods=["POST"])
def login():
    corpo = request.get_json(silent=True) or {}
    username = corpo.get("username")
    password = corpo.get("password")

    if not username or not password:
        return jsonify({"erro": "username e password sao obrigatorios"}), 400

    try:
        resultado = auth_service.autenticar(username, password)
    except AuthError as erro:
        return jsonify({"erro": erro.mensagem}), erro.status

    return jsonify(resultado), 200
