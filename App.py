from flask import Flask, request, redirect, render_template, Blueprint, flash

# Importe os módulos (não as funções individuais, a menos que seja específico)
import cliente
import servico
import veiculo
from db import criar_tabelas, conectar

app = Flask(__name__)
app.secret_key = 'sua_chave_secreta_aqui'

# Crie as tabelas do banco de dados no início da aplicação
criar_tabelas()

# ---------- Blueprint para a página inicial ----------
index_bp = Blueprint('index', __name__)


@index_bp.route('/')
def home():
    return render_template('index.html')


# ---------- Blueprint para clientes ----------
clientes_bp = Blueprint('clientes', __name__)


@clientes_bp.route('/clientes', methods=['GET'])
def clientes_page():
    termo_busca = request.args.get('busca', '').strip()
    clientes = cliente.listar_clientes(termo_busca)
    return render_template('clientes.html', clientes=clientes, busca=termo_busca)


@clientes_bp.route('/clientes/cadastrar', methods=['POST'])
def cadastrar_cliente_route():
    # Captura dos dados básicos
    nome = request.form['nome']
    telefone = request.form['telefone']
    email = request.form['email']
    cpf = request.form['cpf']
    
    # Captura dos NOVOS dados de endereço
    cep = request.form['cep']
    rua = request.form['rua']
    bairro = request.form['bairro']
    cidade = request.form['cidade']
    estado = request.form['estado']

    # Chamada da função de cadastro ATUALIZADA
    sucesso, mensagem = cliente.cadastrar_cliente(nome, telefone, email, cpf, cep, rua, bairro, cidade, estado)
    
    if sucesso:
        flash(mensagem, "success")
    else:
        flash(mensagem, "error")
    return redirect('/clientes')


@clientes_bp.route('/clientes/editar/<int:id>', methods=['GET', 'POST'])
def editar_cliente_route(id):
    if request.method == 'POST':
        # Captura dos dados básicos
        nome = request.form['nome']
        telefone = request.form['telefone']
        email = request.form['email']
        cpf = request.form['cpf']
        
        # Captura dos NOVOS dados de endereço
        cep = request.form['cep']
        rua = request.form['rua']
        bairro = request.form['bairro']
        cidade = request.form['cidade']
        estado = request.form['estado']
        
        # Chamada da função de atualização ATUALIZADA
        sucesso, mensagem = cliente.atualizar_cliente(id, nome, telefone, email, cpf, cep, rua, bairro, cidade, estado)
        
        if sucesso:
            flash(mensagem, "success")
        else:
            flash(mensagem, "error")
        return redirect('/clientes')
    else:
        # A função buscar_cliente_por_id agora já retorna os dados de endereço
        cliente_editar = cliente.buscar_cliente_por_id(id)
        if cliente_editar is None:
            flash("Cliente não encontrado para edição.", "error")
            return redirect('/clientes')

        clientes = cliente.listar_clientes()
        return render_template('clientes.html', clientes=clientes, cliente_editar=cliente_editar)


@clientes_bp.route('/clientes/excluir/<int:id>', methods=['POST'])
def excluir_cliente_route(id):
    sucesso, mensagem = cliente.excluir_cliente(id)
    if sucesso:
        flash(mensagem, "success")
    else:
        flash(mensagem, "error")
    return redirect('/clientes')


# ---------- O restante do arquivo (veículos, serviços, etc.) permanece igual ----------
# ... (todo o resto do seu código App.py continua aqui)
# ---------- Blueprint para veículos ----------
veiculos_bp = Blueprint('veiculos', __name__)


@veiculos_bp.route('/veiculos', methods=['GET'])
def veiculos_page():
    termo_busca = request.args.get('busca', '').strip()
    # veiculo.listar_veiculos agora aceita um filtro
    veiculos_list = veiculo.listar_veiculos(termo_busca)
    clientes_list = cliente.listar_clientes()  # Para o formulário de cadastro/edição

    # Se você quiser filtrar a lista exibida no template com base no termo_busca
    # a função listar_veiculos já faz isso. A filtragem em Python não é mais necessária aqui.

    return render_template('veiculos.html', veiculos=veiculos_list, clientes=clientes_list, busca=termo_busca)


@veiculos_bp.route('/veiculos/cadastrar', methods=['POST'])
def cadastrar_veiculo_route():
    marca = request.form.get('marca')
    modelo = request.form.get('modelo')
    placa = request.form.get('placa')
    cliente_id = request.form.get('cliente_id')

    if not all([marca, modelo, placa, cliente_id]):
        flash("Todos os campos são obrigatórios para cadastrar um veículo.", "error")
        return redirect('/veiculos')

    try:
        cliente_id = int(cliente_id)
        sucesso, mensagem = veiculo.cadastrar_veiculo(marca, modelo, placa, cliente_id)
        if sucesso:
            flash(mensagem, "success")
        else:
            flash(mensagem, "error")
    except ValueError:
        flash("ID do cliente inválido.", "error")
    except Exception as e:
        flash(f"Erro ao cadastrar veículo: {e}", "error")

    return redirect('/veiculos')


@veiculos_bp.route('/veiculos/editar/<int:id>', methods=['GET', 'POST'])
def editar_veiculo_route(id):
    if request.method == 'POST':
        marca = request.form['marca']
        modelo = request.form['modelo']
        placa = request.form['placa']
        cliente_id = request.form['cliente_id']

        sucesso, mensagem = veiculo.editar_veiculo(id, marca, modelo, placa, cliente_id)
        if sucesso:
            flash(mensagem, "success")
        else:
            flash(mensagem, "error")
        return redirect('/veiculos')
    else:
        veiculo_a_editar = veiculo.buscar_veiculo_por_id(id)  # Usando a nova função
        if veiculo_a_editar is None:
            flash("Veículo não encontrado para edição.", "error")
            return redirect('/veiculos')
        clientes = cliente.listar_clientes()
        return render_template('editar_veiculo.html', veiculo=veiculo_a_editar, clientes=clientes)


@veiculos_bp.route('/veiculos/excluir/<int:id>', methods=['POST'])
def excluir_veiculo_route(id):
    sucesso, mensagem = veiculo.excluir_veiculo(id)
    if sucesso:
        flash(mensagem, "success")
    else:
        flash(mensagem, "error")
    return redirect('/veiculos')


# ---------- Blueprint para serviços ----------
servicos_bp = Blueprint('servicos', __name__)


@servicos_bp.route('/servicos', methods=['GET'])
def servicos_page():
    termo_busca = request.args.get('busca', '').strip()  # Pode adicionar busca para serviços também
    servicos = servico.listar_servicos(termo_busca)  # Agora aceita filtro
    return render_template('servicos.html', servicos=servicos, busca=termo_busca)


@servicos_bp.route('/servicos/cadastrar', methods=['POST'])
def cadastrar_servico_route():
    nome = request.form['nome']
    descricao = request.form['descricao']
    valor = request.form['valor']  # Valor deve ser validado para float

    if not all([nome, descricao, valor]):
        flash("Todos os campos são obrigatórios para cadastrar um serviço.", "error")
        return redirect('/servicos')

    try:
        valor = float(valor)
        sucesso, mensagem = servico.cadastrar_servico(nome, descricao, valor)
        if sucesso:
            flash(mensagem, "success")
        else:
            flash(mensagem, "error")
    except ValueError:
        flash("Valor inválido. Use um número para o valor do serviço.", "error")
    except Exception as e:
        flash(f"Erro ao cadastrar serviço: {e}", "error")

    return redirect('/servicos')


@servicos_bp.route('/servicos/editar/<int:id>', methods=['GET', 'POST'])
def editar_servico_route(id):
    if request.method == 'POST':
        nome = request.form['nome']
        descricao = request.form['descricao']
        valor = request.form['valor']

        if not all([nome, descricao, valor]):
            flash("Todos os campos são obrigatórios para editar um serviço.", "error")
            return redirect(f'/servicos/editar/{id}')  # Redireciona de volta para a edição

        try:
            valor = float(valor)
            sucesso, mensagem = servico.editar_servico(id, nome, descricao, valor)
            if sucesso:
                flash(mensagem, "success")
            else:
                flash(mensagem, "error")
        except ValueError:
            flash("Valor inválido. Use um número para o valor do serviço.", "error")
        except Exception as e:
            flash(f"Erro ao editar serviço: {e}", "error")

        return redirect('/servicos')
    else:
        servico_a_editar = servico.buscar_servico_por_id(id)  # Usando a nova função
        if servico_a_editar is None:
            flash("Serviço não encontrado para edição.", "error")
            return redirect('/servicos')
        return render_template('editar_servico.html', servico=servico_a_editar)


@servicos_bp.route('/servicos/excluir/<int:id>', methods=['POST'])
def excluir_servico_route(id):
    sucesso, mensagem = servico.excluir_servico(id)
    if sucesso:
        flash(mensagem, "success")
    else:
        flash(mensagem, "error")
    return redirect('/servicos')


# ---------- Blueprint para agendamentos ----------
agendamentos_bp = Blueprint('agendamentos', __name__)


# Funções de DB para agendamentos (ideais para um módulo 'agendamento.py')
# Mantidas aqui por enquanto para ver a lógica, mas a recomendação é mover
def verificar_conflito(data, hora):
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute("SELECT COUNT(*) FROM agendamentos WHERE data = ? AND hora = ?", (data, hora))
        conflito = cursor.fetchone()[0]
        conexao.close()
        return conflito > 0
    except Exception as e:
        print(f"Erro ao verificar conflito de agendamento: {e}")
        return False


def listar_agendamentos(termo_busca=None):  # Agora aceita termo_busca
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        query = '''SELECT agendamentos.id, clientes.nome AS cliente_nome, veiculos.placa AS veiculo_placa,
                           servicos.nome AS servico_nome, agendamentos.data, agendamentos.hora
                   FROM agendamentos
                   JOIN clientes ON agendamentos.cliente_id = clientes.id
                   JOIN veiculos ON agendamentos.veiculo_id = veiculos.id
                   JOIN servicos ON agendamentos.servico_id = servicos.id'''

        params = []
        if termo_busca:
            query += ''' WHERE clientes.nome LIKE ? OR veiculos.placa LIKE ? OR servicos.nome LIKE ?'''
            params = [f'%{termo_busca}%', f'%{termo_busca}%', f'%{termo_busca}%']

        query += ' ORDER BY agendamentos.data, agendamentos.hora'

        cursor.execute(query, params)
        agendamentos_raw = cursor.fetchall()
        conexao.close()

        # Converte para lista de dicionários para facilitar o uso no template
        return [{
            "id": agendamento[0],
            "cliente_nome": agendamento[1],
            "veiculo_placa": agendamento[2],
            "servico_nome": agendamento[3],
            "data": agendamento[4],
            "hora": agendamento[5]
        } for agendamento in agendamentos_raw]
    except Exception as e:
        print(f"Erro ao listar agendamentos: {e}")
        return []


@agendamentos_bp.route('/agendamentos', methods=['GET'])
def agendamentos_page():
    termo_busca = request.args.get('busca', '').strip()
    agendamentos = listar_agendamentos(termo_busca)  # Passa o termo de busca

    # ATENÇÃO: As listas para os dropdowns devem ser listadas AQUI para serem passadas ao template!
    clientes = cliente.listar_clientes()
    veiculos = veiculo.listar_veiculos()
    servicos = servico.listar_servicos()

    return render_template('agendamentos.html',
                           agendamentos=agendamentos,
                           clientes=clientes,  # Passando clientes para o formulário
                           veiculos=veiculos,  # Passando veículos para o formulário
                           servicos=servicos,  # Passando serviços para o formulário
                           busca=termo_busca)  # Passa o termo de busca de volta para o template


@agendamentos_bp.route('/agendamentos/cadastrar', methods=['POST'])  # Só POST para submissão
def cadastrar_agendamento_route():  # Renomeado para maior clareza
    cliente_id = request.form.get('cliente_id')
    veiculo_id = request.form.get('veiculo_id')
    servico_id = request.form.get('servico_id')
    data = request.form.get('data')
    hora = request.form.get('hora')

    # Validação básica
    if not all([cliente_id, veiculo_id, servico_id, data, hora]):
        flash("Todos os campos são obrigatórios para cadastrar um agendamento.", "error")
        return redirect('/agendamentos')

    try:
        cliente_id = int(cliente_id)
        veiculo_id = int(veiculo_id)
        servico_id = int(servico_id)
    except ValueError:
        flash("IDs de cliente, veículo ou serviço inválidos.", "error")
        return redirect('/agendamentos')

    if verificar_conflito(data, hora):
        flash("Horário já ocupado, tente outro horário.", "error")
        return redirect('/agendamentos')

    # Se não houver conflito, insere o agendamento no banco de dados
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        # CORREÇÃO: Usar 'data' e 'hora' separadamente, conforme schema do DB
        cursor.execute('''INSERT INTO agendamentos (cliente_id, veiculo_id, servico_id, data, hora)
                          VALUES (?, ?, ?, ?, ?)''', (cliente_id, veiculo_id, servico_id, data, hora))
        conexao.commit()
        flash("Agendamento realizado com sucesso!", "success")
    except Exception as e:
        flash(f"Erro ao agendar: {e}", "error")
        print(f"Erro no agendamento: {e}")  # Para depuração no console
    finally:
        conexao.close()

    return redirect('/agendamentos')


# ---------- Registro dos blueprints ----------
app.register_blueprint(index_bp)
app.register_blueprint(clientes_bp)
app.register_blueprint(veiculos_bp)
app.register_blueprint(servicos_bp)
app.register_blueprint(agendamentos_bp)

# ---------- Início da aplicação ----------
if __name__ == '__main__':
    app.run(debug=True)