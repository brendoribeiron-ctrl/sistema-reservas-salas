import hashlib
import sqlite3

from models.models_usuario import cadastro

"""
a função "conferir_cpf" valida apenas se o cpf tem 11 digitos
vc passa a variável "cpf" se tiver menos ou mais que 11 digitos ela retorna "False"
se tiver 11 dígitos númericos retorna "True"
"""
def conferir_cpf(cpf):
    permitidos = "1234567890"
    if len(cpf) != 11:
        return False

    for bit in cpf:
        if bit not in permitidos:
            return False

    return True


def senha_hash(senha):
    #senha = "brendo"
    cod = senha.encode('utf-8')
    hash2 = hashlib.sha256(cod).hexdigest()
    #print(hash)
    return hash2

def validar_hash(senha, hash_salvo):
    return senha_hash(senha) == hash_salvo


class UsuarioJaExiste(Exception):
    def __init__(self, campo):
        super().__init__(campo)
        self.campo = campo  # "cpf" ou "matricula"


def criar_usuario(tipo, nome, matricula, cpf, senha):
    try:
        cadastro(nome, cpf, matricula, tipo, senha_hash(senha))
    except sqlite3.IntegrityError as e:
        # o SQLite informa a coluna repetida, ex.: "UNIQUE constraint failed: usuarios.cpf"
        for campo in ("cpf", "matricula"):
            if f"usuarios.{campo}" in str(e):
                raise UsuarioJaExiste(campo) from e
        raise

#Essa função valida os dados, se o cpf for inválido ela mostra que oq está errado é o CPF e não outra coisa
def validar_dados(dados):
    erros = {}
    if not conferir_cpf(dados["cpf"]):
        erros["cpf"] = "CPF deve ter 11 dígitos numéricos"
    if dados["nome"] == "":
        erros["nome"] = "O nome não pode estar vazio"
    if dados["tipo"] not in ("aluno", "professor", "admin"):
        erros["tipo"] = "Informe um tipo válido"
    if dados["matricula"] == "":
        erros["matricula"] = "a matricula não pode estar vazia"
    if dados["senha"] == "":
        erros["senha"] = "A senha não pode estar vazia"
    return erros


