"""
Módulo de banco de dados do Sistema de Gestão Acadêmica.

Aqui uso SQLite, que já vem embutido no Python (não precisa instalar nada).
Este arquivo é responsável só por duas coisas:
1. Abrir a conexão com o banco
2. Criar as tabelas, caso ainda não existam
"""

import sqlite3
import os

# O banco fica salvo na mesma pasta do projeto, em um arquivo .db
DB_PATH = os.path.join(os.path.dirname(__file__), "academico.db")


def get_connection():
    """Retorna uma conexão com o banco, com chaves estrangeiras ativadas."""
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.row_factory = sqlite3.Row
    return conn


def criar_tabelas():
    """
    Cria as 3 tabelas do sistema (alunos, cursos e matrículas), caso ainda
    não existam. É chamada uma vez, no início do programa (main.py).
    """
    conn = get_connection()
    cursor = conn.cursor()

    # Tabela de alunos
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alunos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            matricula TEXT NOT NULL UNIQUE,
            email TEXT,
            data_cadastro TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Tabela de cursos
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cursos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            carga_horaria INTEGER
        )
    """)

    # Tabela de matrículas: liga um aluno a um curso e guarda a nota.
    # A cláusula UNIQUE impede que o mesmo aluno seja matriculado
    # duas vezes no mesmo curso.
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS matriculas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            aluno_id INTEGER NOT NULL,
            curso_id INTEGER NOT NULL,
            nota REAL,
            data_matricula TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (aluno_id) REFERENCES alunos (id) ON DELETE CASCADE,
            FOREIGN KEY (curso_id) REFERENCES cursos (id) ON DELETE CASCADE,
            UNIQUE (aluno_id, curso_id)
        )
    """)

    conn.commit()
    conn.close()
