import sqlite3
from datetime import datetime

from models.reserva import (
    buscar_reserva,
    cancelar_reserva_db,
    listar_reservas,
    reserva_db,
)
from models.sala import buscar_sala

FORMATO = "%Y-%m-%d %H:%M"


class ReservaInvalida(Exception):
    """Erro de regra de negócio, a mensagem pode ser mostrada ao usuário."""


def parse_data(texto):
    try:
        return datetime.strptime(texto.strip(), FORMATO)
    except ValueError:
        raise ReservaInvalida("Data inválida. Use o formato AAAA-MM-DD HH:MM") from None


def criar_reserva(id_sala, id_usuario, inicio_txt, final_txt, id_disciplina=None):
    inicio = parse_data(inicio_txt)
    final = parse_data(final_txt)
    if final <= inicio:
        raise ReservaInvalida("O horário final deve ser depois do inicial.")
    if inicio < datetime.now():
        raise ReservaInvalida("Não é possível reservar no passado.")
    sala = buscar_sala(id_sala)
    if sala is None or not sala[3]:
        raise ReservaInvalida("Sala inexistente ou inativa.")
    try:
        return reserva_db(
            id_sala, id_usuario,
            inicio.strftime(FORMATO), final.strftime(FORMATO),
            id_disciplina,
        )
    except sqlite3.IntegrityError as e:
        if "Conflito" in str(e):  # mensagem do trigger do database.py
            raise ReservaInvalida("Essa sala já está reservada nesse horário.") from e
        raise


def cancelar_reserva(id_reserva, id_usuario, tipo):
    reserva = buscar_reserva(id_reserva)
    if reserva is None:
        raise ReservaInvalida("Reserva não encontrada.")
    if reserva[2] == "cancelada":
        raise ReservaInvalida("Essa reserva já foi cancelada.")
    if reserva[1] != id_usuario and tipo != "admin":
        raise ReservaInvalida("Você só pode cancelar as suas próprias reservas.")
    cancelar_reserva_db(id_reserva)


def reservas_do_usuario(id_usuario):
    return listar_reservas(id_usuario=id_usuario)


def todas_reservas():
    return listar_reservas()
