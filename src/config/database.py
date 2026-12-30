import os
from dataclasses import dataclass
from contextlib import contextmanager
from typing import Iterator
import ibm_db
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Db2Config:
    database: str
    hostname: str
    port: str
    protocol: str
    username: str
    password: str
    schema: str

    @classmethod
    def from_env(cls) -> "Db2Config":
        required = [
            "DB2_DATABASE",
            "DB2_HOSTNAME",
            "DB2_PORT",
            "DB2_USERNAME",
            "DB2_PASSWORD",
        ]
        missing = [key for key in required if not os.getenv(key)]
        if missing:
            raise ValueError(f"Variáveis de ambiente obrigatórias ausentes: {', '.join(missing)}")

        return cls(
            database=os.environ["DB2_DATABASE"],
            hostname=os.environ["DB2_HOSTNAME"],
            port=os.environ["DB2_PORT"],
            protocol=os.getenv("DB2_PROTOCOL", "TCPIP"),
            username=os.environ["DB2_USERNAME"],
            password=os.environ["DB2_PASSWORD"],
            schema=os.getenv("DB2_SCHEMA", "CONCESSIONARIA").upper(),
        )

    def connection_string(self) -> str:
        return (
            f"DATABASE={self.database};"
            f"HOSTNAME={self.hostname};"
            f"PORT={self.port};"
            f"PROTOCOL={self.protocol};"
            f"UID={self.username};"
            f"PWD={self.password};"
        )


@contextmanager
def get_db2_connection(config: Db2Config) -> Iterator[ibm_db.IBM_DBConnection]:
    conn = None
    try:
        conn = ibm_db.connect(
            config.connection_string(),
            "",
            "",
            {ibm_db.SQL_ATTR_AUTOCOMMIT: ibm_db.SQL_AUTOCOMMIT_OFF},
        )
        if not conn:
            raise ConnectionError(f"Falha ao conectar ao DB2: {ibm_db.conn_errormsg()}")
        yield conn
    finally:
        if conn:
            ibm_db.close(conn)
