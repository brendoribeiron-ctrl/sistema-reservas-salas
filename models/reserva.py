from database import conexao
#aqui manda as reservas para o DB

def reserva_db(id_sala, id_usuario, inicio, final, id_disciplina=None):
    conn = conexao()
    try:

        cursor = conn.execute(""" 
            INSERT INTO reservas
            (id_sala, id_usuario, id_disciplina, horario_inicio, horario_final)
            VALUES (?, ?, ?, ?, ?)""",
            (id_sala, id_usuario, id_disciplina, inicio, final),
        )
        conn.commit() #cursor para quardar o comando sql e commit para salvar os dados 
        return cursor.lastrowid  # id da reserva criada
    finally:
        conn.close()


def listar_reservas(id_usuario=None, id_sala=None, somente_ativas=True):
    sql = """
        SELECT r.id_reserva, s.nome_sala, u.nome_usuario, d.nome_disciplina,
               r.horario_inicio, r.horario_final, r.status, r.id_usuario
        FROM reservas r
        JOIN salas s ON s.id_sala = r.id_sala
        JOIN usuarios u ON u.id_usuario = r.id_usuario
        LEFT JOIN disciplinas d ON d.id_disciplina = r.id_disciplina
        WHERE 1 = 1"""
    params = []
    if somente_ativas:
        sql += " AND r.status = 'ativa'"
    if id_usuario is not None:
        sql += " AND r.id_usuario = ?"
        params.append(id_usuario)
    if id_sala is not None:
        sql += " AND r.id_sala = ?"
        params.append(id_sala)
    sql += " ORDER BY r.horario_inicio"
    conn = conexao()
    try:
        return conn.execute(sql, params).fetchall()
    finally:
        conn.close()


def buscar_reserva(id_reserva):
    conn = conexao()
    try:
        return conn.execute(
            "SELECT id_reserva, id_usuario, status FROM reservas WHERE id_reserva = ?",
            (id_reserva,),
        ).fetchone()
    finally:
        conn.close()


def cancelar_reserva_db(id_reserva):
    conn = conexao()
    try:
        conn.execute("UPDATE reservas SET status = 'cancelada' WHERE id_reserva = ?", (id_reserva,))
        conn.commit()
    finally:
        conn.close()
