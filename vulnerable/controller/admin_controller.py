from flask import Blueprint, jsonify

from controller.security import requer_autenticacao
from service import admin_service

admin_bp = Blueprint("admin", __name__)


@admin_bp.route("/admin/users", methods=["GET"])
@requer_autenticacao
def listar_usuarios():
    usuarios = admin_service.listar_usuarios()
    return jsonify({"count": len(usuarios), "users": usuarios}), 200
