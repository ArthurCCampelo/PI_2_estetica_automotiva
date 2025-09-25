from db import criar_tabelas
from cliente import cadastrar_cliente, listar_clientes
from veiculo import cadastrar_veiculo, listar_veiculos
from servico import cadastrar_servico, listar_servicos
from agendamento import agendar, listar_agendamentos

def menu() -> object:
    print("=== L Brothers - Sistema de Clientes ===")

    while True:
        print("\nMenu:")
        print("1. Cadastrar Cliente")
        print("2. Listar Clientes")
        print("3. Cadastrar Veículo")
        print("4. Listar Veículos")
        print("5. Cadastrar Serviço")
        print("6. Listar Serviços")
        print("7. Agendar Serviço")
        print("8. Ver Agendamentos")
        print("0. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Nome: ")
            telefone = input("Telefone: ")
            email = input("Email: ")
            cpf = input("CPF: ")
            cadastrar_cliente(nome, telefone, email, cpf)

        elif opcao == "2":
            clientes = listar_clientes()
            for cliente in clientes:
                print(cliente)

        elif opcao == "3":
            marca = input("Marca: ")
            modelo = input("Modelo: ")
            placa = input("Placa: ")
            cliente_id = int(input("ID do Cliente: "))
            cadastrar_veiculo(marca, modelo, placa, cliente_id)

        elif opcao == "4":
            veiculos = listar_veiculos()
            for veiculo in veiculos:
                print(f"ID: {veiculo[0]} | {veiculo[1]} {veiculo[2]} | Placa: {veiculo[3]} | Dono: {veiculo[4]}")

        elif opcao == "5":
            nome = input("Nome do serviço: ")
            descricao = input("Descrição: ")
            valor = float(input("Valor: "))
            cadastrar_servico(nome, descricao, valor)

        elif opcao == "6":
            servicos = listar_servicos()
            for servico in servicos:
                print(servico)

        elif opcao == "7":
            cliente_id = int(input("ID do cliente: "))
            veiculo_id = int(input("ID do veículo: "))
            servico_id = int(input("ID do serviço: "))
            data = input("Data (AAAA-MM-DD): ")
            hora = input("Hora (HH:MM): ")
            agendar(cliente_id, veiculo_id, servico_id, data, hora)


        elif opcao == "8":

            agendamentos = listar_agendamentos()  # Isso traz uma LISTA DE DICIONÁRIOS

            for ag in agendamentos:  # Cada 'ag' é um DICIONÁRIO de agendamento

                # Agora, imprima acessando as chaves do dicionário 'ag'

                print(
                    f"ID: {ag['id']} | Cliente: {ag['cliente_nome']} | Veículo: {ag['veiculo_placa']} | Serviço: {ag['servico_nome']} | Data e Hora: {ag['data']} {ag['hora']}")

        elif opcao == "0":
            print("Encerrando o sistema...")
            break

        else:
            print("Opção inválida!")

if __name__ == "__main__":
    criar_tabelas()
    menu()