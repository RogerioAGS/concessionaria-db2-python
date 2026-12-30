from dataclasses import dataclass
from decimal import Decimal

VALID_STATUSES = {"DISPONIVEL", "RESERVADO", "VENDIDO"}


@dataclass
class Veiculo:
    placa: str
    chassi: str
    marca: str
    modelo: str
    ano_fabricacao: int
    cor: str
    preco: Decimal
    status: str = "DISPONIVEL"
    id_veiculo: int | None = None

    def __post_init__(self) -> None:
        self.placa = self.placa.strip().upper()
        self.chassi = self.chassi.strip().upper()
        self.marca = self.marca.strip().upper()
        self.modelo = self.modelo.strip().upper()
        self.cor = self.cor.strip().upper()
        self.status = self.status.strip().upper()

        if len(self.placa) not in (7, 8):
            raise ValueError("Placa deve ter entre 7 e 8 caracteres.")
        if len(self.chassi) != 17:
            raise ValueError("Chassi deve conter exatamente 17 caracteres.")
        if not (1900 <= self.ano_fabricacao <= 2030):
            raise ValueError("Ano de fabricação fora do intervalo válido.")
        if self.preco <= Decimal("0"):
            raise ValueError("Preço deve ser maior que zero.")
        if self.status not in VALID_STATUSES:
            raise ValueError(f"Status inválido. Use um de: {sorted(VALID_STATUSES)}")
