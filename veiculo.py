
from db import conectar  # Assume-se que a função conectar() está no arquivo db.py
import sqlite3

# Função para cadastrar um veículo
def cadastrar_veiculo(marca, modelo, placa, cliente_id):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute('''
        INSERT INTO veiculos (marca, modelo, placa, cliente_id)
        VALUES (?, ?, ?, ?)
    ''', (marca, modelo, placa, cliente_id))
    conexao.commit()
    conexao.close()

# Função para listar todos os veículos
def listar_veiculos():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute('SELECT veiculos.id, veiculos.marca, veiculos.modelo, veiculos.placa, clientes.nome FROM veiculos JOIN clientes ON veiculos.cliente_id = clientes.id')
    veiculos = cursor.fetchall()
    conexao.close()
    return veiculos

# Função para editar um veículo
def editar_veiculo(id, marca, modelo, placa, cliente_id):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute('''
        UPDATE veiculos
        SET marca = ?, modelo = ?, placa = ?, cliente_id = ?
        WHERE id = ?
    ''', (marca, modelo, placa, cliente_id, id))
    conexao.commit()
    conexao.close()

# Função para excluir um veículo
def excluir_veiculo(id):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute('DELETE FROM veiculos WHERE id = ?', (id,))
    conexao.commit()
    conexao.close()


def listar_veiculos(filtro=None):
    """
    Lista todos os veículos ou filtra por marca, modelo ou placa.
    Retorna uma lista de tuplas, onde cada tupla representa um veículo.
    """
    conexao = conectar()
    if conexao is None:
        print("Erro: Não foi possível conectar ao banco de dados.")
        return []

    cursor = conexao.cursor()

    if filtro:
        # Consulta para buscar veículos por marca, modelo ou placa
        cursor.execute('''
            SELECT 
                veiculos.id, 
                veiculos.marca, 
                veiculos.modelo, 
                veiculos.placa, 
                clientes.nome AS cliente_nome 
            FROM veiculos
            JOIN clientes ON veiculos.cliente_id = clientes.id
            WHERE veiculos.marca LIKE ? OR veiculos.modelo LIKE ? OR veiculos.placa LIKE ?
            ORDER BY veiculos.marca, veiculos.modelo
        ''', (f'%{filtro}%', f'%{filtro}%', f'%{filtro}%'))
    else:
        # Consulta para listar todos os veículos com o nome do cliente
        cursor.execute('''
            SELECT 
                veiculos.id, 
                veiculos.marca, 
                veiculos.modelo, 
                veiculos.placa, 
                clientes.nome AS cliente_nome 
            FROM veiculos
            JOIN clientes ON veiculos.cliente_id = clientes.id
            ORDER BY veiculos.marca, veiculos.modelo
        ''')

    veiculos = cursor.fetchall()
    conexao.close()
    return veiculos


def buscar_veiculo_por_id(id):
    """
    Busca um único veículo pelo seu ID.
    Retorna uma tupla (o veículo) ou None se não encontrado.
    """
    conexao = conectar()
    if conexao is None:
        print("Erro: Não foi possível conectar ao banco de dados.")
        return None

    cursor = conexao.cursor()
    cursor.execute('''
        SELECT 
            veiculos.id, 
            veiculos.marca, 
            veiculos.modelo, 
            veiculos.placa, 
            veiculos.cliente_id,
            clientes.nome AS cliente_nome
        FROM veiculos
        JOIN clientes ON veiculos.cliente_id = clientes.id
        WHERE veiculos.id = ?
    ''', (id,))
    veiculo = cursor.fetchone()
    conexao.close()
    return veiculo
# Função para buscar veículo por ID
