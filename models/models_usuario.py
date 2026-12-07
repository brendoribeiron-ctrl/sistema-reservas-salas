from database import conexao


def cadastro(nome, cpf, matricula, tipo, senha_hash):
    conn = conexao()
    try:
        conn.execute(
            "INSERT INTO usuarios (nome_usuario,cpf,matricula,tipo,senha_hash) VALUES(?,?,?,?,?)",
            (nome, cpf, matricula, tipo, senha_hash),
        )
        conn.commit()
    finally:
        conn.close()  # fecha mesmo se o CPF ou a matricula forem repetidos

def bucar_hash(matricula):
    conn = conexao()
    try:
        linha = conn.execute(
        "SELECT senha_hash FROM usuarios WHERE matricula = ?",
        (matricula,),
        ).fetchone()   
    finally:
        conn.close()
    if linha is None:
        return None
    return linha[0]


def buscar_usuario(matricula):
    """Retorna (id_usuario, nome_usuario, tipo) ou None.
    """
    conn = conexao()
    try:
        return conn.execute(
            "SELECT id_usuario, nome_usuario, tipo FROM usuarios WHERE matricula = ?",
            (matricula,),
        ).fetchone()
    finally:
        conn.close()
