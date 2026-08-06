"""Endpoints da versao 1 da API.

Mantidos temporariamente para compatibilidade com o aplicativo mobile antigo.
Depreciados desde 2025-09; remocao prevista para o proximo trimestre.
"""

from flask import Blueprint, jsonify

from service import account_service
from service.account_service import NegocioError

legacy_bp = Blueprint("legacy", __name__)


@legacy_bp.route("/v1/accounts/<account_id>/portfolio", methods=["GET"])
def portfolio_v1(account_id):
    try:
        portfolio = account_service.montar_portfolio(account_id)
    except NegocioError as erro:
        return jsonify({"erro": erro.mensagem}), erro.status
    return jsonify(portfolio), 200
