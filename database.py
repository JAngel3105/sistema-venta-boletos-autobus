import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("boletos.db")


def conectar():
    conexion = sqlite3.connect(DB_PATH)
    conexion.row_factory = sqlite3.Row
    return conexion


def inicializar_bd():
    with conectar() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS ventas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fecha_registro TEXT NOT NULL DEFAULT (datetime('now','localtime')),
                fecha_viaje TEXT NOT NULL,
                asiento INTEGER NOT NULL CHECK(asiento BETWEEN 1 AND 15),
                nombre TEXT NOT NULL,
                UNIQUE(fecha_viaje, asiento)
            )
        """)


def obtener_ventas():
    with conectar() as db:
        filas = db.execute("""
            SELECT id, fecha_registro, fecha_viaje, asiento, nombre
            FROM ventas ORDER BY fecha_registro DESC, id DESC
        """).fetchall()
        return [dict(fila) for fila in filas]


def asientos_ocupados(fecha_viaje):
    if not fecha_viaje:
        return []
    with conectar() as db:
        filas = db.execute("SELECT asiento FROM ventas WHERE fecha_viaje = ?", (fecha_viaje,)).fetchall()
        return [fila["asiento"] for fila in filas]


def guardar_venta(fecha_viaje, asiento, nombre):
    with conectar() as db:
        db.execute(
            "INSERT INTO ventas (fecha_viaje, asiento, nombre) VALUES (?, ?, ?)",
            (fecha_viaje, asiento, nombre)
        )
