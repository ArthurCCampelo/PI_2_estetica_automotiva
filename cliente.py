# cliente.py
from db import conectar
import sqlite3


def cadastrar_cliente(nome, telefone, email, cpf, cep, rua, bairro, cidade, estado):
    conexao = conectar()
    cursor = conexao.cursor()
    try:
        cursor.execute('''
            INSERT INTO clientes (nome, telefone, email, cpf, cep, rua, bairro, cidade, estado)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (nome, telefone, email, cpf, cep, rua, bairro, cidade, estado))
        conexao.commit()
        print("Cliente cadastrado com sucesso.")
        return True, "Cliente cadastrado com sucesso."
    except sqlite3.IntegrityError as e:
        if "UNIQUE constraint failed: clientes.cpf" in str(e):
            return False, "Erro: CPF já cadastrado."
        else:
            return False, f"Erro ao cadastrar cliente: {e}"
    finally:
        conexao.close()


def listar_clientes(termo_busca=None):
    """
    Lista todos os clientes ou filtra por nome ou CPF.
    Retorna uma lista de tuplas, onde cada tupla representa um cliente.
    """
    conexao = conectar()
    if conexao is None:
        print("Erro: Não foi possível conectar ao banco de dados.")
        return []

    cursor = conexao.cursor()
    clientes = []
    try:
        # A query agora seleciona todos os campos, incluindo os de endereço
        query = '''
            SELECT id, nome, telefone, email, cpf, cep, rua, bairro, cidade, estado 
            FROM clientes
        '''
        params = []
        
        if termo_busca:
            termo_busca_like = f'%{termo_busca}%'
            query += ' WHERE nome LIKE ? OR cpf LIKE ? ORDER BY nome'
            params = [termo_busca_like, termo_busca_like]
        else:
            query += ' ORDER BY nome'

        cursor.execute(query, params)
        clientes = cursor.fetchall()
    except sqlite3.Error as e:
        print(f"Erro ao listar clientes: {e}")
    finally:
        conexao.close()
    return clientes


def buscar_cliente_por_id(id_cliente):
    """
    Busca um único cliente pelo seu ID.
    Retorna uma tupla (o cliente) ou None se não encontrado.
    """
    conexao = conectar()
    if conexao is None:
        print("Erro: Não foi possível conectar ao banco de dados.")
        return None

    cursor = conexao.cursor()
    cliente_encontrado = None
    try:
        # A query agora seleciona todos os campos, incluindo os de endereço
        cursor.execute('''
            SELECT id, nome, telefone, email, cpf, cep, rua, bairro, cidade, estado 
            FROM clientes WHERE id = ?
        ''', (id_cliente,))
        cliente_encontrado = cursor.fetchone()
    except sqlite3.Error as e:
        print(f"Erro ao buscar cliente por ID: {e}")
    finally:
        conexao.close()
    return cliente_encontrado


def atualizar_cliente(id, nome, telefone, email, cpf, cep, rua, bairro, cidade, estado):
    conexao = conectar()
    cursor = conexao.cursor()
    try:
        cursor.execute('''
            UPDATE clientes
            SET nome = ?, telefone = ?, email = ?, cpf = ?, 
                cep = ?, rua = ?, bairro = ?, cidade = ?, estado = ?
            WHERE id = ?
        ''', (nome, telefone, email, cpf, cep, rua, bairro, cidade, estado, id))
        conexao.commit()
        print("Cliente atualizado com sucesso.")
        return True, "Cliente atualizado com sucesso."
    except sqlite3.IntegrityError as e:
        if "UNIQUE constraint failed: clientes.cpf" in str(e):
            return False, "Erro: CPF já cadastrado para outro cliente."
        else:
            return False, f"Erro ao atualizar cliente: {e}"
    except sqlite3.Error as e:
        return False, f"Erro ao atualizar cliente: {e}"
    finally:
        conexao.close()


def excluir_cliente(id):
    conexao = conectar()
    cursor = conexao.cursor()
    try:
        cursor.execute('DELETE FROM clientes WHERE id = ?', (id,))
        conexao.commit()
        print("Cliente excluído com sucesso.")
        return True, "Cliente excluído com sucesso."
    except sqlite3.Error as e:
        print(f"Erro ao excluir cliente: {e}")
        return False, f"Erro ao excluir cliente: {e}"
    finally:
        conexao.close()