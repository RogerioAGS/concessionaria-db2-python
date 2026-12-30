from decimal import Decimal
import sys
import unittest
from unittest.mock import MagicMock

sys.modules.setdefault("ibm_db", MagicMock())

from src.models.veiculo import Veiculo
from src.services.veiculo_service import VeiculoService


class TestVeiculoService(unittest.TestCase):
    def setUp(self) -> None:
        self.repo = MagicMock()
        self.service = VeiculoService(self.repo)

    def test_cadastrar_veiculo_sucesso(self) -> None:
        self.repo.buscar_por_placa.return_value = None
        veiculo = self.service.cadastrar_veiculo(
            placa="abc1d23",
            chassi="9bwzzz377vt004251",
            marca="toyota",
            modelo="corolla",
            ano_fabricacao=2025,
            cor="prata",
            preco_raw="158900.00",
        )
        self.assertEqual(veiculo.placa, "ABC1D23")
        self.assertEqual(veiculo.preco, Decimal("158900.00"))
        self.repo.inserir.assert_called_once()

    def test_bloquear_placa_duplicada(self) -> None:
        self.repo.buscar_por_placa.return_value = Veiculo(
            placa="ABC1D23",
            chassi="9BWZZZ377VT004251",
            marca="TOYOTA",
            modelo="COROLLA",
            ano_fabricacao=2025,
            cor="PRATA",
            preco=Decimal("158900.00"),
        )
        with self.assertRaises(ValueError):
            self.service.cadastrar_veiculo(
                placa="ABC1D23",
                chassi="9BWZZZ377VT004252",
                marca="TOYOTA",
                modelo="COROLLA",
                ano_fabricacao=2025,
                cor="PRATA",
                preco_raw="158900.00",
            )


if __name__ == "__main__":
    unittest.main()
