import sqlite3

from models.sala import criar_disciplina, criar_sala, definir_ativa, listar_disciplinas, listar_salas


def mostrar_salas(somente_ativas=True):
    salas = listar_salas(somente_ativas)
    if not salas:
        print("Nenhuma sala cadastrada.")
        return salas
    print(f"{'ID':<4}{'Sala':<25}{'Capacidade':<12}Status")
    for id_sala, nome, cap, ativa in salas:
        print(f"{id_sala:<4}{nome:<25}{cap:<12}{'ativa' if ativa else 'inativa'}")
    return salas


def mostrar_disciplinas():
    disciplinas = listar_disciplinas()
    if not disciplinas:
        print("Nenhuma disciplina cadastrada.")
    for id_disc, nome in disciplinas:
        print(f"{id_disc} - {nome}")
    return disciplinas


def tela_cadastro_sala():
    print("|  Cadastrar sala  |")
    nome = input("Nome da sala: ").strip()
    if not nome:
        print("O nome não pode estar vazio.")
        return
    try:
        capacidade = int(input("Capacidade: "))
        if capacidade <= 0:
            raise ValueError
    except ValueError:
        print("A capacidade deve ser um número maior que zero.")
        return
    try:
        criar_sala(nome, capacidade)
        print("Sala cadastrada!")
    except sqlite3.IntegrityError:
        print("Já existe uma sala com esse nome.")


def tela_ativar_sala():
    salas = mostrar_salas(somente_ativas=False)
    if not salas:
        return
    try:
        id_sala = int(input("ID da sala: "))
    except ValueError:
        print("Digite um número válido.")
        return
    atual = next((s for s in salas if s[0] == id_sala), None)
    if atual is None:
        print("Sala não encontrada.")
        return
    definir_ativa(id_sala, not atual[3])
    print("Sala desativada." if atual[3] else "Sala ativada.")


def tela_cadastro_disciplina():
    nome = input("Nome da disciplina: ").strip()
    if not nome:
        print("O nome não pode estar vazio.")
        return
    try:
        criar_disciplina(nome)
        print("Disciplina cadastrada!")
    except sqlite3.IntegrityError:
        print("Já existe uma disciplina com esse nome.")
