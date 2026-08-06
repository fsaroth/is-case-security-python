class User:
    def __init__(self, user_id, username, password, role, account_id,
                 email=None, cpf=None, telefone=None, ativo=True):
        self.user_id = user_id
        self.username = username
        self.password = password
        self.role = role
        self.account_id = account_id
        self.email = email
        self.cpf = cpf
        self.telefone = telefone
        self.ativo = ativo

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "username": self.username,
            "password": self.password,
            "role": self.role,
            "account_id": self.account_id,
            "email": self.email,
            "cpf": self.cpf,
            "telefone": self.telefone,
            "ativo": self.ativo,
        }

    def __repr__(self):
        return f"<User {self.user_id} username={self.username} role={self.role}>"
