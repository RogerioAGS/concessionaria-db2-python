from decimal import Decimal, InvalidOperation
from typing import List, Optional
from src.models.veiculo import Veiculo
from src.repositories.veiculo_repository import VeiculoRepository


class VeiculoService:
    def __init__(self, repository: VeiculoRepository) -> None:
        self.repository = repository

    def cadastrar_veiculo(
        self,
        placa: str,
        chassi: str,
        marca: str,
        modelo: str,
        ano_fabricacao: int,
        cor: str,
        preco_raw: str,
        status: str = "DISPONIVEL",
    ) -> Veiculo:
        try:
            preco = Decimal(preco_raw.replace(",", ".").strip())
        except (InvalidOperation, AttributeError) as exc:
            raise ValueError("Preço inválido. Informe um valor numérico, ex.: 95000.00.") from exc

        existente = self.repository.buscar_por_placa(placa)
        if existente:
            raise ValueError(f"Já existe um veículo cadastrado com a placa {placa.strip().upper()}.")

        veiculo = Veiculo(
            placa=placa,
            chassi=chassi,
            marca=marca,
            modelo=modelo,
            ano_fabricacao=ano_fabricacao,
            cor=cor,
            preco=preco,
            status=status,
        )
        self.repository.inserir(veiculo)
        return veiculo

    def consultar_veiculos(
        self,
        marca: Optional[str] = None,
        status: Optional[str] = None,
    ) -> List[Veiculo]:
        return self.repository.consultar(marca=marca, status=status)
