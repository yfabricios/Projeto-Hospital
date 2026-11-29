import base64

class Cliente:
    def __init__(self, id, nome, email, fone, senha, foto=None):
        self.set_id(id)
        self.set_nome(nome)
        self.set_email(email)
        self.set_fone(fone)
        self.set_senha(senha)
        self.set_foto(foto)
    
    try:
        def set_id(self, id):
            if id < 0: raise ValueError("Id deve ser positivo")
            self.__id = id
    except ValueError as e:
        print('id menor que zero: ', e)

    try:
        def set_nome(self, nome):
            if nome == "": raise ValueError("Nome deve ser informado")
            self.__nome = nome
    except ValueError as e:
        print('Não tem nada escrito: ', e)

    try:
        def set_email(self, email):
            if email == "": raise ValueError("E-mail deve ser informado")
            self.__email = email
    except ValueError as e:
        print('Não tem nada escrito: ', e)

    try:
        def set_fone(self, fone):
            if fone == "": raise ValueError("Fone deve ser informado")
            self.__fone = fone
    except ValueError as e:
        print('Não tem nada escrito: ', e)

    try:
        def set_senha(self, senha):
            if senha == "": raise ValueError("Senha deve ser informada")
            self.__senha = senha
    except ValueError as e:
        print('Não tem nada escrito: ', e)
        
    def set_foto(self, foto): self.__foto = foto

    def get_id(self) : return self.__id
    def get_nome(self) : return self.__nome
    def get_email(self) : return self.__email
    def get_fone(self) : return self.__fone
    def get_senha(self) : return self.__senha
    def get_foto(self) : return self.__foto

    def __str__(self):
        return f"{self.__id} - {self.__nome} - {self.__email} - {self.__fone}"
    
    def to_dict(self):
        return { "id":self.__id, "nome":self.__nome, "email":self.__email, "fone":self.__fone }

    def to_json(self):
        foto = base64.b64encode(self.__foto).decode("ascii") if self.__foto else None
        return { "id":self.__id, "nome":self.__nome, "email":self.__email, "fone":self.__fone, "senha":self.__senha, "foto":foto }
    
    @staticmethod
    def from_json(dic):
        foto = base64.b64decode(dic["foto"]) if dic.get("foto") else None
        return Cliente(dic["id"], dic["nome"], dic["email"], dic["fone"], dic["senha"], foto)