from database import conexao


def criar_sala(nome, capacidade):
    conn = conexao()
    try:
        cursor = conn.execute(
            "INSERT INTO salas (nome_sala, capacidade) VALUES (?, ?)",
            (nome, capacidade),
        )
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()


def listar_salas(somente_ativas=True):
    conn = conexao()
    try:
        sql = "SELECT id_sala, nome_sala, capacidade, ativa FROM salas"
        if somente_ativas:
            sql += " WHERE ativa = 1"
        return conn.execute(sql + " ORDER BY nome_sala").fetchall()
    finally:
        conn.close()


def buscar_sala(id_sala):
    conn = conexao()
    try:
        return conn.execute(
            "SELECT id_sala, nome_sala, capacidade, ativa FROM salas WHERE id_sala = ?",
            (id_sala,),
        ).fetchone()
    finally:
        conn.close()


def definir_ativa(id_sala, ativa):
    conn = conexao()
    try:
        conn.execute("UPDATE salas SET ativa = ? WHERE id_sala = ?", (1 if ativa else 0, id_sala))
        conn.commit()
    finally:
        conn.close()


def criar_disciplina(nome):
    conn = conexao()
    try:
        cursor = conn.execute("INSERT INTO disciplinas (nome_disciplina) VALUES (?)", (nome,))
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()


def listar_disciplinas():
    conn = conexao()
    try:
        return conn.execute(
            "SELECT id_disciplina, nome_disciplina FROM disciplinas ORDER BY nome_disciplina"
        ).fetchall()
    finally:
        conn.close()
