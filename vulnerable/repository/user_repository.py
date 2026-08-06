from repository import database


def buscar_por_username(username):
    for usuario in database.USERS.values():
        if usuario.username == username:
            return usuario
    return None


def buscar_por_id(user_id):
    return database.USERS.get(int(user_id)) if user_id is not None else None


def listar_todos():
    return list(database.USERS.values())
