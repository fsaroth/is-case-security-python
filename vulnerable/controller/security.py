"""Utilitários de autenticação para a camada de controle."""

from functools import wraps

from flask import request, g, jsonify

from service.auth_service import decodificar_token, AuthError


def _extrair_token():
    cabecalho = request.headers.get("Authorization", "")
    if cabecalho.startswith("Bearer "):
        return cabecalho[7:].strip()
    if cabecalho:
        return cabecalho.strip()
    return request.args.get("token")


def requer_autenticacao(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        token = _extrair_token()
        if not token:
            return jsonify({"erro": "Token nao informado"}), 401
        try:
            g.usuario = decodificar_token(token)
        except AuthError as erro:
            return jsonify({"erro": erro.mensagem}), erro.status
        return func(*args, **kwargs)

    return wrapper
