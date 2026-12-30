from src.config.database import Db2Config
from src.repositories.veiculo_repository import VeiculoRepository
from src.services.veiculo_service import VeiculoService


def exibir_menu() -> None:
    print("\n=== CONCESSIONÁRIA DB2 - GESTÃO DE VEÍCULOS ===")
    print("1. Cadastrar veículo")
    print("2. Consultar veículos (todos / filtros)")
    print("3. Buscar veículo por placa")
    print("0. Sair")


def main() -> None:
    try:
        config = Db2Config.from_env()
        service = VeiculoService(VeiculoRepository(config))
    except Exception as exc:
        print(f"[ERRO DE CONFIGURAÇÃO] {exc}")
        return

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        try:
            if opcao == "1":
                veiculo = service.cadastrar_veiculo(
                    placa=input("Placa: "),
                    chassi=input("Chassi (17 chars): "),
                    marca=input("Marca: "),
                    modelo=input("Modelo: "),
                    ano_fabricacao=int(input("Ano de fabricação: ").strip()),
                    cor=input("Cor: "),
                    preco_raw=input("Preço (ex: 112500.00): "),
                )
                print(f"[OK] Veículo {veiculo.placa} cadastrado com sucesso.")
            elif opcao == "2":
                marca = input("Filtrar por marca (Enter para ignorar): ").strip() or None
                status = input("Filtrar por status DISPONIVEL/RESERVADO/VENDIDO (Enter para ignorar): ").strip() or None
                lista = service.consultar_veiculos(marca=marca, status=status)
                if not lista:
                    print("Nenhum veículo encontrado.")
                for v in lista:
                    print(f"[{v.id_veiculo}] {v.placa} | {v.marca} {v.modelo} ({v.ano_fabricacao}) | R$ {v.preco} | {v.status}")
            elif opcao == "3":
                placa = input("Placa: ")
                v = service.repository.buscar_por_placa(placa)
                if not v:
                    print("Veículo não encontrado.")
                else:
                    print(f"{v.placa} - {v.marca} {v.modelo} - Chassi: {v.chassi} - R$ {v.preco} - {v.status}")
            elif opcao == "0":
                print("Encerrando...")
                break
            else:
                print("Opção inválida.")
        except Exception as exc:
            print(f"[ERRO] {exc}")


if __name__ == "__main__":
    main()
