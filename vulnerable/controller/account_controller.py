from flask import Blueprint, request, jsonify, g

from controller.security import requer_autenticacao
from service import account_service, order_service
from service.account_service import NegocioError

account_bp = Blueprint("account", __name__)


@account_bp.route("/accounts/<account_id>/portfolio", methods=["GET"])
@requer_autenticacao
def consultar_portfolio(account_id):
    try:
        portfolio = account_service.montar_portfolio(account_id)
    except NegocioError as erro:
        return jsonify({"erro": erro.mensagem}), erro.status
    return jsonify(portfolio), 200


@account_bp.route("/accounts/<account_id>/statements", methods=["GET"])
@requer_autenticacao
def consultar_extratos(account_id):
    limit = request.args.get("limit")
    limit = int(limit) if limit is not None else None

    try:
        extratos = account_service.montar_extratos(account_id, limit)
    except NegocioError as erro:
        return jsonify({"erro": erro.mensagem}), erro.status
    return jsonify(extratos), 200


@account_bp.route("/accounts/<account_id>/orders", methods=["POST"])
@requer_autenticacao
def criar_ordem(account_id):
    corpo = request.get_json(silent=True) or {}

    try:
        ordem = order_service.criar_ordem(account_id, corpo, g.usuario)
    except NegocioError as erro:
        return jsonify({"erro": erro.mensagem}), erro.status

    return jsonify(ordem.to_dict()), 201
