from repository import user_repository


def listar_usuarios():
    return [usuario.to_dict() for usuario in user_repository.listar_todos()]
