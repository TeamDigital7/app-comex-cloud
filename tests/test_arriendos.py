"""Regresion de Arriendos con las facturas que reporto Contabilidad.

Se ejecuta con:  pip install pytest reportlab && python -m pytest tests -q
"""
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from modules import arriendos  # noqa: E402
from tests.facturas_modelo import MODELOS  # noqa: E402


class Archivo:
    """Lo minimo de un archivo subido por Streamlit."""

    def __init__(self, nombre, datos):
        self.name = nombre
        self._datos = datos
        self.size = len(datos)

    def getvalue(self):
        return self._datos


@pytest.mark.parametrize("nombre", sorted(MODELOS))
def test_factura_modelo(nombre):
    generar, esperado = MODELOS[nombre]
    control, facturas, _ = arriendos.process_pdf(Archivo(f"{nombre}.pdf", generar()))

    assert len(facturas) == 1
    factura = facturas[0]
    assert factura["# Factura"] == esperado["# Factura"]
    assert factura["Cuadra Base"] == "Si", factura

    obtenido = [(fila["MES"], fila["Concepto"], fila["SOLES"]) for fila in control]
    assert obtenido == [(m, c, pytest.approx(v, abs=0.005)) for m, c, v in esperado["filas"]]

    for fila in control:
        assert fila["Fecha"] == esperado["Fecha"]
        assert fila["# Factura"] == esperado["# Factura"]
        assert fila["RAZON SOCIAL"]
        if "Tienda" in esperado:
            assert fila["Tienda"] == esperado["Tienda"]
        # Nada se baja con IGV: el importe con IGV es siempre mayor.
        assert fila["Importe con IGV"] > fila["SOLES"]


def test_renta_doble_no_se_pierde():
    filas = [
        {"# Factura": "F1", "Tienda": "X", "Concepto": "RENTA MINIMA", "Periodo Desde": "2026-12-01",
         "SOLES": 100.0},
        {"# Factura": "F1", "Tienda": "X", "Concepto": "RENTA MINIMA", "Periodo Desde": "2026-12-01",
         "SOLES": 100.0},
    ]
    assert len(arriendos.descartar_duplicados(filas)) == 2


def test_valor_sin_igv_por_fila():
    assert arriendos.valor_sin_igv_de_fila([692.23, 0.0, 816.83, 816.83]) == 692.23
    assert arriendos.valor_sin_igv_de_fila([1, 1364.09, 0.0, 1609.63, 1609.63]) == 1364.09


def test_igv_con_porcentaje_delante():
    from forus_parsing import find_money
    assert find_money("Moneda: SOLES IGV: %18.00\nIGV S/ 1,863.51", ["IGV"]) == 1863.51


def test_moneda_bajo_el_rotulo_y_pie_con_dolares():
    from forus_parsing import detect_currency_document
    texto = ("Moneda Fecha Venc. Hecho Por\nSOL 2026-12-14\n"
             "SOLES: ABONAR EN CUENTA ... DOLARES: ABONAR EN CUENTA 0005110630")
    assert detect_currency_document(texto) == "PEN"
    assert detect_currency_document("SON: DOS MIL CON 00/100 DOLARES AMERICANOS") == "USD"
