"""
Camada de serviços: contém as regras de negócio (CRUD) para
alunos, cursos e matrículas.
"""

import sqlite3
from database import get_connection


class ErroServico(Exception):
    """Erro de regra de negócio, para ser tratado pela interface."""
    pass


# ---------------------- ALUNOS ----------------------

def cadastrar_aluno(nome, matricula, email=""):
    if not nome.strip() or not matricula.strip():
        raise ErroServico("Nome e matrícula são obrigatórios.")
    conn = get_connection()
    try:
        conn.execute(
            "INSERT INTO alunos (nome, matricula, email) VALUES (?, ?, ?)",
            (nome.strip(), matricula.strip(), email.strip()),
        )
        conn.commit()
    except sqlite3.IntegrityError:
        raise ErroServico(f"Já existe um aluno com a matrícula '{matricula}'.")
    finally:
        conn.close()


def listar_alunos():
    conn = get_connection()
    alunos = conn.execute("SELECT * FROM alunos ORDER BY nome").fetchall()
    conn.close()
    return alunos


def buscar_aluno(termo):
    """Busca por nome (parcial) ou matrícula (exata)."""
    conn = get_connection()
    alunos = conn.execute(
        "SELECT * FROM alunos WHERE nome LIKE ? OR matricula = ?",
        (f"%{termo}%", termo),
    ).fetchall()
    conn.close()
    return alunos


def atualizar_aluno(aluno_id, nome=None, email=None):
    conn = get_connection()
    aluno = conn.execute("SELECT * FROM alunos WHERE id = ?", (aluno_id,)).fetchone()
    if not aluno:
        conn.close()
        raise ErroServico("Aluno não encontrado.")
    novo_nome = nome.strip() if nome else aluno["nome"]
    novo_email = email.strip() if email is not None else aluno["email"]
    conn.execute(
        "UPDATE alunos SET nome = ?, email = ? WHERE id = ?",
        (novo_nome, novo_email, aluno_id),
    )
    conn.commit()
    conn.close()


def excluir_aluno(aluno_id):
    conn = get_connection()
    cur = conn.execute("DELETE FROM alunos WHERE id = ?", (aluno_id,))
    conn.commit()
    conn.close()
    if cur.rowcount == 0:
        raise ErroServico("Aluno não encontrado.")


# ---------------------- CURSOS ----------------------

def cadastrar_curso(nome, carga_horaria):
    if not nome.strip():
        raise ErroServico("Nome do curso é obrigatório.")
    conn = get_connection()
    conn.execute(
        "INSERT INTO cursos (nome, carga_horaria) VALUES (?, ?)",
        (nome.strip(), carga_horaria),
    )
    conn.commit()
    conn.close()


def listar_cursos():
    conn = get_connection()
    cursos = conn.execute("SELECT * FROM cursos ORDER BY nome").fetchall()
    conn.close()
    return cursos


def excluir_curso(curso_id):
    conn = get_connection()
    cur = conn.execute("DELETE FROM cursos WHERE id = ?", (curso_id,))
    conn.commit()
    conn.close()
    if cur.rowcount == 0:
        raise ErroServico("Curso não encontrado.")


# ---------------------- MATRÍCULAS / NOTAS ----------------------

def matricular_aluno(aluno_id, curso_id):
    conn = get_connection()
    aluno = conn.execute("SELECT id FROM alunos WHERE id = ?", (aluno_id,)).fetchone()
    curso = conn.execute("SELECT id FROM cursos WHERE id = ?", (curso_id,)).fetchone()
    if not aluno or not curso:
        conn.close()
        raise ErroServico("Aluno ou curso inexistente.")
    try:
        conn.execute(
            "INSERT INTO matriculas (aluno_id, curso_id) VALUES (?, ?)",
            (aluno_id, curso_id),
        )
        conn.commit()
    except sqlite3.IntegrityError:
        raise ErroServico("Este aluno já está matriculado neste curso.")
    finally:
        conn.close()


def lancar_nota(aluno_id, curso_id, nota):
    if not (0 <= nota <= 10):
        raise ErroServico("A nota deve estar entre 0 e 10.")
    conn = get_connection()
    cur = conn.execute(
        "UPDATE matriculas SET nota = ? WHERE aluno_id = ? AND curso_id = ?",
        (nota, aluno_id, curso_id),
    )
    conn.commit()
    conn.close()
    if cur.rowcount == 0:
        raise ErroServico("Matrícula não encontrada para esse aluno/curso.")


def historico_aluno(aluno_id):
    conn = get_connection()
    registros = conn.execute("""
        SELECT c.nome AS curso, m.nota
        FROM matriculas m
        JOIN cursos c ON c.id = m.curso_id
        WHERE m.aluno_id = ?
        ORDER BY c.nome
    """, (aluno_id,)).fetchall()
    conn.close()
    return registros
