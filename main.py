"""
Sistema de Gestão Acadêmica
Interface de linha de comando (CLI).

Execução: python main.py
"""

from database import criar_tabelas
import servicos as sv
from servicos import ErroServico


def pausa():
    input("\nPressione ENTER para continuar...")


def menu_principal():
    print("""
==============================
  SISTEMA DE GESTÃO ACADÊMICA
==============================
1. Alunos
2. Cursos
3. Matrículas e Notas
0. Sair
""")
    return input("Escolha uma opção: ").strip()


def menu_alunos():
    while True:
        print("""
--- ALUNOS ---
1. Cadastrar aluno
2. Listar alunos
3. Buscar aluno (nome ou matrícula)
4. Atualizar aluno
5. Excluir aluno
0. Voltar
""")
        op = input("Escolha uma opção: ").strip()
        try:
            if op == "1":
                nome = input("Nome: ")
                matricula = input("Matrícula: ")
                email = input("E-mail (opcional): ")
                sv.cadastrar_aluno(nome, matricula, email)
                print(">> Aluno cadastrado com sucesso!")
            elif op == "2":
                imprimir_alunos(sv.listar_alunos())
            elif op == "3":
                termo = input("Nome ou matrícula: ")
                imprimir_alunos(sv.buscar_aluno(termo))
            elif op == "4":
                aluno_id = int(input("ID do aluno: "))
                nome = input("Novo nome (ENTER para manter): ")
                email = input("Novo e-mail (ENTER para manter): ")
                sv.atualizar_aluno(aluno_id, nome or None, email if email else None)
                print(">> Aluno atualizado!")
            elif op == "5":
                aluno_id = int(input("ID do aluno: "))
                sv.excluir_aluno(aluno_id)
                print(">> Aluno excluído!")
            elif op == "0":
                break
            else:
                print("Opção inválida.")
        except ErroServico as e:
            print(f"[Erro] {e}")
        except ValueError:
            print("[Erro] Entrada inválida, use números onde solicitado.")
        pausa()


def menu_cursos():
    while True:
        print("""
--- CURSOS ---
1. Cadastrar curso
2. Listar cursos
3. Excluir curso
0. Voltar
""")
        op = input("Escolha uma opção: ").strip()
        try:
            if op == "1":
                nome = input("Nome do curso: ")
                carga = int(input("Carga horária (horas): "))
                sv.cadastrar_curso(nome, carga)
                print(">> Curso cadastrado com sucesso!")
            elif op == "2":
                imprimir_cursos(sv.listar_cursos())
            elif op == "3":
                curso_id = int(input("ID do curso: "))
                sv.excluir_curso(curso_id)
                print(">> Curso excluído!")
            elif op == "0":
                break
            else:
                print("Opção inválida.")
        except ErroServico as e:
            print(f"[Erro] {e}")
        except ValueError:
            print("[Erro] Entrada inválida, use números onde solicitado.")
        pausa()


def menu_matriculas():
    while True:
        print("""
--- MATRÍCULAS E NOTAS ---
1. Matricular aluno em curso
2. Lançar nota
3. Ver histórico de um aluno
0. Voltar
""")
        op = input("Escolha uma opção: ").strip()
        try:
            if op == "1":
                aluno_id = int(input("ID do aluno: "))
                curso_id = int(input("ID do curso: "))
                sv.matricular_aluno(aluno_id, curso_id)
                print(">> Matrícula realizada!")
            elif op == "2":
                aluno_id = int(input("ID do aluno: "))
                curso_id = int(input("ID do curso: "))
                nota = float(input("Nota (0 a 10): "))
                sv.lancar_nota(aluno_id, curso_id, nota)
                print(">> Nota lançada!")
            elif op == "3":
                aluno_id = int(input("ID do aluno: "))
                registros = sv.historico_aluno(aluno_id)
                if not registros:
                    print("Nenhum registro encontrado para este aluno.")
                else:
                    print("\nCurso                          Nota")
                    print("-" * 40)
                    for r in registros:
                        nota = r["nota"] if r["nota"] is not None else "—"
                        print(f"{r['curso']:<30} {nota}")
            elif op == "0":
                break
            else:
                print("Opção inválida.")
        except ErroServico as e:
            print(f"[Erro] {e}")
        except ValueError:
            print("[Erro] Entrada inválida, use números onde solicitado.")
        pausa()


def imprimir_alunos(alunos):
    if not alunos:
        print("Nenhum aluno encontrado.")
        return
    print("\nID   Nome                       Matrícula   E-mail")
    print("-" * 65)
    for a in alunos:
        print(f"{a['id']:<4} {a['nome']:<26} {a['matricula']:<11} {a['email'] or ''}")


def imprimir_cursos(cursos):
    if not cursos:
        print("Nenhum curso encontrado.")
        return
    print("\nID   Nome                       Carga Horária")
    print("-" * 50)
    for c in cursos:
        print(f"{c['id']:<4} {c['nome']:<26} {c['carga_horaria']}")


def main():
    criar_tabelas()
    while True:
        op = menu_principal()
        if op == "1":
            menu_alunos()
        elif op == "2":
            menu_cursos()
        elif op == "3":
            menu_matriculas()
        elif op == "0":
            print("Encerrando o sistema. Até logo!")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
