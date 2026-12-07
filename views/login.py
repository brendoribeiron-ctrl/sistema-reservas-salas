import sqlite3

from models.models_usuario import cadastro
from services.usuario_service import *
from models.models_usuario import bucar_hash, buscar_usuario
from views.reservas import menu_principal
"""
dados é um dicionário que armazenas todas as variáveis
o erros pega o valor retornado pela funcao de validacao
se vinher False o sistema reinicia e informa o erro
se vinher True o sistema aceita, roda o cadastro no db e quebra o ciclo
"""
def tela_cadastro_usuarios():
    print("|  Tela de Cadastro  |")
    while True:
        try:
            #dados armazenos em uma lista 
            dados = {}
            dados["nome"] = input("Nome de usuário: ")
            dados["cpf"] = input("CPF (11 digitos sem pontuação): ")
            dados["matricula"] = input("matricula: ")
            dados["tipo"] = input("Aluno ou professor: ").lower()
            dados["senha"] = input("senha: ")
            

            erros = validar_dados(dados) #validar os dados
            Hash = senha_hash(dados["senha"])
            if not erros:
                cadastro(
                    dados["nome"],
                    dados["cpf"],
                    dados["matricula"],
                    dados["tipo"],
                    Hash
                ) #cadastrar os dados no banco
                break
            for msg in erros.values():
                print(msg)
        except sqlite3.IntegrityError:  
            print("CPF ou Matricula inválidos")
            
def tela_selecao():
    while True:
        print("="*20,"Sistema de reserva da salas","="*20 )
        try:
            print("| Login |")
            print("Digite")
            print("1 - Logar")
            print("2 - Cadastrar novo usuário")
            print("0 - Sair")
            
            selecao = input("Digite aqui: ")
            if selecao == "1":
                tela_login()
            elif selecao == "2":
                tela_cadastro_usuarios()
            elif selecao == "0":
                break
            else:
                print("Digite uma opção válida!")
        except ValueError:
            print("Digite algo válido!")


def tela_login():
    print("|  Tela de login  |")
    matricula = input("matricula: ")
    senha = input("senha: ")
    hash_salvo = bucar_hash(matricula)
    if hash_salvo is None or not validar_hash(senha, hash_salvo):
        print("Matrícula ou senha incorretas.")
        return
    menu_principal(buscar_usuario(matricula))
