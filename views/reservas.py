from datetime import datetime

from models.reserva import listar_reservas
from models.sala import listar_salas
from services.reserva_service import (
    ReservaInvalida,
    cancelar_reserva,
    criar_reserva,
    reservas_do_usuario,
    todas_reservas,
)
from views.salas import (
    mostrar_disciplinas,
    mostrar_salas,
    tela_ativar_sala,
    tela_cadastro_disciplina,
    tela_cadastro_sala,
)


def _linha_reserva(r, status):
    id_r, sala, usuario, disciplina, inicio, final, _, _ = r
    return f"  #{id_r} | {sala} | {usuario} | {disciplina or '-'} | {inicio[11:]} -> {final[11:]} | {status}"


def _mostrar_por_dia(reservas, status):
    dia_atual = None
    for r in reservas:
        dia = r[4][:10]
        if dia != dia_atual:
            dia_atual = dia
            print(f"{dia[8:]}/{dia[5:7]}/{dia[:4]}")
        print(_linha_reserva(r, status(r)))


def mostrar_reservas(reservas):
    if not reservas:
        print("Nenhuma reserva encontrada.")
        return
    agora = datetime.now().strftime("%Y-%m-%d %H:%M")
    passadas = [r for r in reservas if r[5] <= agora]
    proximas = [r for r in reservas if r[5] > agora]
    if proximas:
        print("--- Em andamento / próximas ---")
        _mostrar_por_dia(proximas, lambda r: "em andamento" if r[4] <= agora else "agendada")
    if passadas:
        print("--- Já realizadas ---")
        _mostrar_por_dia(passadas, lambda r: "concluída")


def _pedir_data():
    """Aceita Enter (hoje), DD/MM/AAAA, DD/MM (ano atual) ou AAAA-MM-DD. Retorna 'AAAA-MM-DD' ou None."""
    texto = input("Dia (Enter = hoje, ex: 25/12): ").strip()
    if not texto:
        return datetime.now().strftime("%Y-%m-%d")
    for formato in ("%d/%m/%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(texto, formato).strftime("%Y-%m-%d")
        except ValueError:
            pass
    try:
        d = datetime.strptime(texto, "%d/%m")
        return d.replace(year=datetime.now().year).strftime("%Y-%m-%d")
    except ValueError:
        print("Dia inválido. Use por exemplo 25/12 ou 25/12/2026.")
        return None


def _pedir_hora(pergunta):
    """Aceita 14:00, 14h, 14h30 ou 14. Retorna 'HH:MM' ou None."""
    texto = input(pergunta).strip().lower().replace("h", ":")
    if texto.endswith(":"):
        texto += "00"
    if texto.isdigit():
        texto += ":00"
    try:
        return datetime.strptime(texto, "%H:%M").strftime("%H:%M")
    except ValueError:
        print("Hora inválida. Use por exemplo 14:00 ou 14h30.")
        return None


def _mostrar_disponibilidade(dia):
    """Lista as salas ativas e os horários já ocupados no dia. Retorna as salas."""
    salas = listar_salas()
    if not salas:
        print("Nenhuma sala cadastrada.")
        return salas
    reservas = [r for r in listar_reservas() if r[4].startswith(dia)]
    print(f"Salas em {dia[8:]}/{dia[5:7]}/{dia[:4]}:")
    print(f"{'ID':<4}{'Sala':<22}{'Cap.':<6}Ocupada em")
    for id_sala, nome, cap, _ in salas:
        ocupados = [f"{r[4][11:]}-{r[5][11:]}" for r in reservas if r[1] == nome]
        print(f"{id_sala:<4}{nome:<22}{cap:<6}{', '.join(ocupados) if ocupados else 'livre o dia todo'}")
    return salas


def tela_reservar(usuario):
    id_usuario = usuario[0]
    print("|  Nova reserva  |")
    dia = _pedir_data()
    if dia is None:
        return
    if not _mostrar_disponibilidade(dia):
        return
    try:
        id_sala = int(input("ID da sala: "))
    except ValueError:
        print("Digite um número válido.")
        return
    hora_ini = _pedir_hora("Hora de início (ex: 14:00): ")
    if hora_ini is None:
        return
    hora_fim = _pedir_hora("Hora de fim (ex: 16:00): ")
    if hora_fim is None:
        return
    inicio, final = f"{dia} {hora_ini}", f"{dia} {hora_fim}"
    id_disciplina = None
    if mostrar_disciplinas():
        resp = input("ID da disciplina (Enter para nenhuma): ").strip()
        if resp:
            try:
                id_disciplina = int(resp)
            except ValueError:
                print("Disciplina inválida.")
                return
    try:
        id_reserva = criar_reserva(id_sala, id_usuario, inicio, final, id_disciplina)
        print(f"Reserva #{id_reserva} criada com sucesso!")
    except ReservaInvalida as e:
        print(e)
    except Exception as e:  # ex.: disciplina inexistente (chave estrangeira)
        print(f"Não foi possível reservar: {e}")


def tela_minhas_reservas(usuario):
    mostrar_reservas(reservas_do_usuario(usuario[0]))


def tela_cancelar(usuario):
    mostrar_reservas(reservas_do_usuario(usuario[0]) if usuario[2] != "admin" else todas_reservas())
    try:
        id_reserva = int(input("ID da reserva a cancelar: "))
    except ValueError:
        print("Digite um número válido.")
        return
    try:
        cancelar_reserva(id_reserva, usuario[0], usuario[2])
        print("Reserva cancelada.")
    except ReservaInvalida as e:
        print(e)


def menu_principal(usuario):
    """usuario = (id_usuario, nome_usuario, tipo)"""
    admin = usuario[2] == "admin"
    professor = usuario[2] in ("professor", "admin")
    while True:
        print(f"\n=== Olá, {usuario[1]} ({usuario[2]}) ===")
        print("1 - Ver salas")
        print("2 - Reservar sala")
        print("3 - Minhas reservas")
        print("4 - Cancelar reserva")
        print("6 - Cadastrar sala")
        if professor:
            print("8 - Cadastrar disciplina")
        if admin:
            print("5 - Ver todas as reservas")
            print("7 - Ativar/desativar sala")
        print("0 - Sair (logout)")
        op = input("Digite aqui: ").strip()
        if op == "1":
            mostrar_salas()
        elif op == "2":
            tela_reservar(usuario)
        elif op == "3":
            tela_minhas_reservas(usuario)
        elif op == "4":
            tela_cancelar(usuario)
        elif admin and op == "5":
            mostrar_reservas(todas_reservas())
        elif op == "6":
            tela_cadastro_sala()
        elif admin and op == "7":
            tela_ativar_sala()
        elif professor and op == "8":
            tela_cadastro_disciplina()
        elif op == "0":
            break
        else:
            print("Opção inválida!")
