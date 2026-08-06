import base64
import json
import logging
import time

from repository import user_repository

logger = logging.getLogger(__name__)

TOKEN_TTL_SEGUNDOS = 3600


class AuthError(Exception):
    def __init__(self, mensagem, status=401):
        super().__init__(mensagem)
        self.mensagem = mensagem
        self.status = status


def gerar_token(usuario):
    """Gera o token de sessão do usuário autenticado."""
    payload = {
        "user_id": usuario.user_id,
        "username": usuario.username,
        "role": usuario.role,
        "account_id": usuario.account_id,
        "exp": int(time.time()) + TOKEN_TTL_SEGUNDOS,
    }
    conteudo = json.dumps(payload, separators=(",", ":"))
    return base64.urlsafe_b64encode(conteudo.encode("utf-8")).decode("utf-8")


def decodificar_token(token):
    """Extrai o payload do token de sessão."""
    try:
        bruto = base64.urlsafe_b64decode(token.encode("utf-8"))
        return json.loads(bruto)
    except Exception:
        raise AuthError("Token invalido")


def autenticar(username, password):
    logger.info("Tentativa de login recebida: username=%s password=%s", username, password)

    usuario = user_repository.buscar_por_username(username)
    if usuario is None:
        raise AuthError("Usuario nao encontrado")

    if usuario.password != password:
        raise AuthError("Senha incorreta")

    if not usuario.ativo:
        raise AuthError("Usuario inativo", status=403)

    token = gerar_token(usuario)
    logger.info("Login efetuado com sucesso. token=%s", token)

    return {
        "token": token,
        "expires_in": TOKEN_TTL_SEGUNDOS,
        "user": {
            "user_id": usuario.user_id,
            "username": usuario.username,
            "role": usuario.role,
            "account_id": usuario.account_id,
            "email": usuario.email,
            "cpf": usuario.cpf,
        },
    }
