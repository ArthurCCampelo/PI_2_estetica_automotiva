# servico.py
from db import conectar
import sqlite3  # Boa prática ter aqui também


# Função para cadastrar um serviço
def cadastrar_servico(nome, descricao, valor):
    conexao = conectar()
    cursor = conexao.cursor()
    try:
        cursor.execute('''INSERT INTO servicos (nome, descricao, valor) VALUES (?, ?, ?)''', (nome, descricao, valor))
        conexao.commit()
        print("Serviço cadastrado com sucesso.")
        return True, "Serviço cadastrado com sucesso."
    except sqlite3.Error as e:
        print(f"Erro ao cadastrar serviço: {e}")
        return False, f"Erro ao cadastrar serviço: {e}"
    finally:
        conexao.close()


# Função para listar todos os serviços
def listar_servicos(filtro=None):  # <--- ESTA FUNÇÃO PRECISA ESTAR AQUI
    """
    Lista todos os serviços ou filtra por nome ou descrição.
    Retorna uma lista de tuplas, onde cada tupla representa um serviço.
    """
    conexao = conectar()
    if conexao is None:
        print("Erro: Não foi possível conectar ao banco de dados.")
        return []

    cursor = conexao.cursor()
    servicos = []
    try:
        if filtro:
            filtro = f'%{filtro}%'
            cursor.execute('''
                SELECT id, nome, descricao, valor 
                FROM servicos
                WHERE nome LIKE ? OR descricao LIKE ?
                ORDER BY nome
            ''', (filtro, filtro))
        else:
            cursor.execute('''
                SELECT id, nome, descricao, valor 
                FROM servicos
                ORDER BY nome
            ''')

        servicos = cursor.fetchall()
    except sqlite3.Error as e:
        print(f"Erro ao listar serviços: {e}")
    finally:
        conexao.close()
    return servicos


# Função para buscar um único serviço por ID
def buscar_servico_por_id(id):  # <--- ESTA FUNÇÃO TAMBÉM É ÚTIL
    """
    Busca um único serviço pelo seu ID.
    Retorna uma tupla (o serviço) ou None se não encontrado.
    """
    conexao = conectar()
    if conexao is None:
        print("Erro: Não foi possível conectar ao banco de dados.")
        return None

    cursor = conexao.cursor()
    servico_encontrado = None
    try:
        cursor.execute('''
            SELECT id, nome, descricao, valor
            FROM servicos
            WHERE id = ?
        ''', (id,))
        servico_encontrado = cursor.fetchone()
    except sqlite3.Error as e:
        print(f"Erro ao buscar serviço por ID: {e}")
    finally:
        conexao.close()
    return servico_encontrado


# Função para editar um serviço existente
def editar_servico(id, nome, descricao, valor):
    conexao = conectar()
    cursor = conexao.cursor()
    try:
        cursor.execute('''
            UPDATE servicos
            SET nome = ?, descricao = ?, valor = ?
            WHERE id = ?
        ''', (nome, descricao, valor, id))
        conexao.commit()
        print(f"Serviço de ID {id} alterado com sucesso.")
        return True, "Serviço alterado com sucesso."
    except sqlite3.Error as e:
        print(f"Erro ao editar serviço: {e}")
        return False, f"Erro ao editar serviço: {e}"
    finally:
        conexao.close()


# Função para excluir um serviço
def excluir_servico(id):
    conexao = conectar()
    cursor = conexao.cursor()
    try:
        cursor.execute('DELETE FROM servicos WHERE id = ?', (id,))
        conexao.commit()
        print(f"Serviço de ID {id} excluído com sucesso.")
        return True, "Serviço excluído com sucesso."
    except sqlite3.Error as e:
        print(f"Erro ao excluir serviço: {e}")
        return False, f"Erro ao excluir serviço: {e}"
    finally:
        conexao.close()
