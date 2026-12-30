from decimal import Decimal
from typing import List, Optional
import ibm_db
from src.config.database import Db2Config, get_db2_connection
from src.models.veiculo import Veiculo


class VeiculoRepository:
    def __init__(self, config: Db2Config) -> None:
        self.config = config
        self.table = f"{config.schema}.VEICULOS"

    def inserir(self, veiculo: Veiculo) -> None:
        sql = f"""
            INSERT INTO {self.table}
                (PLACA, CHASSI, MARCA, MODELO, ANO_FABRICACAO, COR, PRECO, STATUS)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """
        with get_db2_connection(self.config) as conn:
            try:
                stmt = ibm_db.prepare(conn, sql)
                params = (
                    veiculo.placa,
                    veiculo.chassi,
                    veiculo.marca,
                    veiculo.modelo,
                    veiculo.ano_fabricacao,
                    veiculo.cor,
                    str(veiculo.preco),
                    veiculo.status,
                )
                if not ibm_db.execute(stmt, params):
                    raise RuntimeError(f"Erro ao inserir veículo: {ibm_db.stmt_errormsg(stmt)}")
                ibm_db.commit(conn)
            except Exception:
                ibm_db.rollback(conn)
                raise

    def buscar_por_placa(self, placa: str) -> Optional[Veiculo]:
        sql = f"""
            SELECT ID_VEICULO, PLACA, CHASSI, MARCA, MODELO, ANO_FABRICACAO, COR, PRECO, STATUS
            FROM {self.table}
            WHERE PLACA = ?
        """
        with get_db2_connection(self.config) as conn:
            stmt = ibm_db.prepare(conn, sql)
            ibm_db.execute(stmt, (placa.strip().upper(),))
            row = ibm_db.fetch_assoc(stmt)
            if not row:
                return None
            return self._map_row(row)

    def consultar(
        self,
        marca: Optional[str] = None,
        status: Optional[str] = None,
    ) -> List[Veiculo]:
        clauses = ["1=1"]
        params: list[object] = []

        if marca:
            clauses.append("MARCA = ?")
            params.append(marca.strip().upper())
        if status:
            clauses.append("STATUS = ?")
            params.append(status.strip().upper())

        sql = f"""
            SELECT ID_VEICULO, PLACA, CHASSI, MARCA, MODELO, ANO_FABRICACAO, COR, PRECO, STATUS
            FROM {self.table}
            WHERE {' AND '.join(clauses)}
            ORDER BY MARCA, MODELO, ID_VEICULO
        """
        veiculos: List[Veiculo] = []
        with get_db2_connection(self.config) as conn:
            stmt = ibm_db.prepare(conn, sql)
            ibm_db.execute(stmt, tuple(params))
            row = ibm_db.fetch_assoc(stmt)
            while row:
                veiculos.append(self._map_row(row))
                row = ibm_db.fetch_assoc(stmt)
        return veiculos

    @staticmethod
    def _map_row(row: dict) -> Veiculo:
        return Veiculo(
            id_veiculo=int(row["ID_VEICULO"]),
            placa=str(row["PLACA"]),
            chassi=str(row["CHASSI"]),
            marca=str(row["MARCA"]),
            modelo=str(row["MODELO"]),
            ano_fabricacao=int(row["ANO_FABRICACAO"]),
            cor=str(row["COR"]),
            preco=Decimal(str(row["PRECO"])),
            status=str(row["STATUS"]),
        )
