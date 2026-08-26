# Sistema de Gestão Acadêmica

Projeto desenvolvido em **Python** com o objetivo de organizar informações
acadêmicas de forma simples e eficiente, permitindo o cadastro, consulta,
atualização e exclusão de dados de alunos, cursos e matrículas.

## Objetivo

Praticar lógica de programação, organização de banco de dados e
estruturação de um sistema completo, do zero, usando apenas recursos
nativos do Python (sem bibliotecas externas).

## Tecnologias utilizadas

- **Python 3**
- **SQLite** (banco de dados nativo do Python, via módulo `sqlite3`)
- **VS Code** como ambiente de desenvolvimento

## Funcionalidades

- Cadastro, listagem, busca, atualização e exclusão de **alunos**
- Cadastro, listagem e exclusão de **cursos**
- Matrícula de alunos em cursos
- Lançamento de notas
- Consulta de histórico acadêmico por aluno

## Estrutura do projeto

```
sistema_academico/
├── database.py   # criação das tabelas e conexão com o banco
├── servicos.py   # regras de negócio (cadastrar, buscar, validar, etc.)
├── main.py        # menu interativo no terminal
└── README.md
```

A separação em três arquivos foi pensada para deixar claro o papel de
cada parte do sistema: **banco de dados**, **regras de negócio** e
**interface com o usuário**.

## Como executar

1. Ter o Python 3 instalado ([python.org](https://www.python.org/downloads/))
2. Baixar os arquivos do projeto na mesma pasta
3. Abrir a pasta no VS Code
4. No terminal, rodar:

```bash
python main.py
```

Na primeira execução, o arquivo `academico.db` é criado automaticamente
— não é necessário nenhuma configuração adicional.

## Aprendizados

Este projeto foi minha primeira experiência estruturando uma aplicação
completa: desde o modelo de dados até a interface de uso, passando por
tratamento de erros (ex: matrícula duplicada, nota fora do intervalo
permitido) e organização de código em módulos.

## Próximos passos

- Interface gráfica (Tkinter ou versão web com Flask)
- Geração de relatórios (médias, aprovados/reprovados)
- Testes automatizados com `pytest`
