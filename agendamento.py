from db import conectar

def verificar_conflito(data, hora):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute('''SELECT COUNT(*) FROM agendamentos WHERE data = ? AND hora = ?''', (data, hora))
    conflito = cursor.fetchone()[0]
    conexao.close()
    return conflito > 0

def agendar(cliente_id, veiculo_id, servico_id, data, hora):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute('''INSERT INTO agendamentos (cliente_id, veiculo_id, servico_id, data, hora) VALUES (?, ?, ?, ?, ?)''',
                   (cliente_id, veiculo_id, servico_id, data, hora))
    conexao.commit()
    conexao.close()

def listar_agendamentos():
    try:
        conexao = conectar()  # Conecta ao banco de dados
        cursor = conexao.cursor()

        # Consulta SQL para listar agendamentos com join em outras tabelas
        cursor.execute('''SELECT agendamentos.id, clientes.nome AS cliente_nome, veiculos.placa AS veiculo_placa,
                                  servicos.nome AS servico_nome, agendamentos.data, agendamentos.hora
                           FROM agendamentos
                           JOIN clientes ON agendamentos.cliente_id = clientes.id
                           JOIN veiculos ON agendamentos.veiculo_id = veiculos.id
                           JOIN servicos ON agendamentos.servico_id = servicos.id
                           ORDER BY agendamentos.data, agendamentos.hora''')

        # Recupera todos os resultados da consulta
        agendamentos = cursor.fetchall()

        # Fecha a conexão
        conexao.close()

        # Retorna uma lista de dicionários para facilitar o uso nos templates
        return [{
            "id": agendamento[0],
            "cliente_nome": agendamento[1],
            "veiculo_placa": agendamento[2],
            "servico_nome": agendamento[3],
            "data": agendamento[4],
            "hora": agendamento[5]
        } for agendamento in agendamentos]

    except Exception as e:
        print(f"Erro ao listar agendamentos: {e}")
        return []  # Em caso de erro, retorna uma lista vazia

