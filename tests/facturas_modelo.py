"""PDFs de prueba que copian el diseno de las facturas reales de los centros comerciales.

Cada factura se dibuja con el texto en las mismas columnas que el original, para
que pdfplumber la lea como leeria la de verdad: cabeceras en tabla, detalle con
cantidad, unidad, descripcion e importes, y el bloque de totales al costado del
importe en letras. Los importes son los de las facturas reportadas por
Contabilidad en diciembre de 2026.

Cada modelo trae tambien lo que el control tiene que sacar de el, que es lo que
verifica tests/test_arriendos.py.
"""
import io

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


def dibujar(lineas):
    """PDF de una pagina a partir de (x, y, texto, tamano) en puntos desde arriba."""
    salida = io.BytesIO()
    hoja = canvas.Canvas(salida, pagesize=A4)
    alto = A4[1]
    for x, y, texto, tamano in lineas:
        hoja.setFont("Helvetica", tamano)
        hoja.drawString(x, alto - y, texto)
    hoja.showPage()
    hoja.save()
    return salida.getvalue()


def _fila_open(y, cantidad, detalle, unitario, venta):
    """Fila del detalle de Open Plaza y Mall Aventura (formato Falabella)."""
    return [
        (60, y, cantidad, 6), (95, y, "NIU", 6), (120, y, detalle, 6),
        (330, y, unitario, 6), (400, y, "0.00", 6), (460, y, venta, 6), (520, y, venta, 6),
    ]


def _cabecera_open(numero, establecimiento, emision, contrato, mall, emisor="Open Plaza S.A.C.",
                   ruc="20266409461"):
    return [
        (400, 60, f"R.U.C. N° {ruc}", 10),
        (60, 80, "O P E N", 18),
        (400, 80, "FACTURA ELECTRÓNICA", 10),
        (400, 100, f"N° {numero}", 10),
        (60, 110, emisor, 8),
        (60, 120, "Av Angamos Este 1805 - Piso 8 - Surquillo", 7),
        (60, 150, f"Establecimiento : {establecimiento}", 6),
        (60, 165, "Razón Social : PERU FORUS S.A.", 6),
        (380, 165, f"Fecha De Emisión : {emision}", 6),
        (60, 175, "Dirección : CAL.AMADOR MERINO REYNA NRO. 267 INT. 1101", 6),
        (380, 175, "Fecha De Vencimiento : 2026-12-05", 6),
        (380, 185, f"Número de Contrato : {contrato}", 6),
        (60, 195, "RUC : 20514811271", 6),
        (380, 195, "N° Documento SAP : 6000044986", 6),
        (380, 205, f"Mall : {mall}", 6),
        (60, 225, "Cantidad", 6), (95, 225, "U. M.", 6), (200, 225, "Detalle", 6),
        (330, 225, "V. Unitario", 6), (400, 225, "Descuento", 6),
        (460, 225, "Precio Venta Unitario por Item", 6), (530, 225, "Total", 6),
        (120, 238, "OBLIGACIONES EMANADAS SEGÚN CONTRATO", 6),
    ]


def _totales_open(y, letras, gravadas, igv, total):
    return [
        (60, y, f"SON: {letras}", 6),
        (400, y, "OP. GRAVADAS", 6), (480, y, "S/", 6), (520, y, gravadas, 6),
        (400, y + 10, "OP. INAFECTAS", 6), (480, y + 10, "S/", 6), (520, y + 10, "0.00", 6),
        (60, y + 12, "SIRVASE CANCELAR ESTE DOCUMENTO A LA SIGUIENTE CUENTA BANCARIA", 6),
        (400, y + 20, "OP. EXONERADAS", 6), (480, y + 20, "S/", 6), (520, y + 20, "0.00", 6),
        (400, y + 30, "IGV (18%)", 6), (480, y + 30, "S/", 6), (520, y + 30, igv, 6),
        (400, y + 40, "TOTAL", 6), (480, y + 40, "S/", 6), (520, y + 40, total, 6),
    ]


def open_plaza_angamos():
    lineas = _cabecera_open("F003- 00013861", "Av Tomás Marsano 1805LIMA", "2026-11-12", "6063",
                            "Op Angamos")
    lineas += _fila_open(250, "1", "Frío 01.10.2026-31.10.2026", "546.42", "644.78")
    lineas += _fila_open(260, "1", "Ingresos Servicios Comerciales 01.10.2026-31.10.2026", "692.23", "816.83")
    lineas += _totales_open(420, "MIL CUATROCIENTOS SESENTA Y UNO CON 61/100 SOLES",
                            "1,238.65", "222.96", "1,461.61")
    return dibujar(lineas)


def open_plaza_piura():
    lineas = _cabecera_open("F006- 00012430", "Av. Andrés Avelino Cáceres 147PIURA", "2026-11-12",
                            "653", "Op Piura")
    lineas += _fila_open(250, "1", "Fondo Promoción 01.10.2026-31.10.2026", "484.07", "571.20")
    lineas += _fila_open(260, "1", "Ingresos Servicios Comerciales 01.10.2026-31.10.2026", "620.56", "732.26")
    lineas += _fila_open(270, "1", "Frío 01.10.2026-31.10.2026", "1,364.09", "1,609.63")
    lineas += _totales_open(420, "DOS MIL NOVECIENTOS TRECE CON 09/100 SOLES",
                            "2,468.72", "444.37", "2,913.09")
    return dibujar(lineas)


def mall_aventura():
    lineas = _cabecera_open("F002- 00032592", "Avenida Porongoche Nro 500 Paucarpata Arequipa",
                            "2026-12-10", "3003259", "Mall Aventura Arequipa",
                            emisor="RAZÓN SOCIAL: MALL AVENTURA S.A.", ruc="20601315051")
    lineas[1] = (60, 80, "MALL AVENTURA", 9)
    lineas[-1] = (120, 238, "OBLIGACIONES EMANADAS DEL CONTRATO DE SUBARRENDAMIENTO", 6)
    detalle = [
        ("ARRIENDO MÍNIMO", "10,292.99", "12,145.73"),
        ("ARRIENDO MÍNIMO", "10,292.99", "12,145.73"),
        ("ARRIENDO PORCENTUAL", "3,233.80", "3,815.88"),
        ("FONDO PROMOCIÓN", "1,591.39", "1,877.84"),
        ("CONTRIBUCIONES", "484.66", "571.90"),
        ("RECUPERO DE GASTOS COMUNES", "2,162.53", "2,551.79"),
        ("COMISIÓN DE ADMINISTRACIÓN", "108.13", "127.59"),
        ("COMISIÓN DE ADMINISTRACIÓN", "24.23", "28.59"),
        ("INGRESOS SERVICIOS COMERCIALES", "944.50", "1,114.51"),
    ]
    for indice, (detalle_texto, unitario, venta) in enumerate(detalle):
        lineas += _fila_open(250 + 9 * indice, "1", detalle_texto, unitario, venta)
    lineas += _totales_open(420, "TREINTA Y CUATRO MIL TRESCIENTOS OCHENTA Y CINCO CON 56/100 SOLES",
                            "29,135.22", "5,244.34", "34,379.56")
    return dibujar(lineas)


def american_group():
    lineas = [
        (150, 60, "INMOBILIARIA AMERICAN GROUP", 10),
        (400, 60, "R.U.C. N° 20510874537", 10),
        (150, 72, "S.A.", 10),
        (400, 82, "FACTURA ELECTRÓNICA", 10),
        (150, 84, "SANTUARIO NRO. 1323. URB. ZARATE, SAN JUAN DE LURIGANCHO", 6),
        (400, 104, "FT01 N° 00001981", 10),
        (60, 130, "Cliente : PERU FORUS S.A.", 6), (380, 130, "Moneda: SOLES", 6), (500, 130, "IGV: %18.00", 6),
        (60, 140, "RUC : 20514811271", 6),
        (60, 150, "Dirección : CAL.AMADOR MERINO REYNA NRO. 267 INT. 1101", 6),
        (60, 160, "Ciudad : SAN ISIDRO", 6),
        (60, 180, "Fecha de Emisión:", 6), (150, 180, "Condición de Pago:", 6),
        (260, 180, "Orden de Compra:", 6), (370, 180, "Fecha de Vencimiento:", 6),
        (470, 180, "N° Guía de Remisión:", 6),
        (60, 190, "06/11/2026", 6), (150, 190, "CREDITO 10 DIAS", 6), (370, 190, "20/11/2026", 6),
        (60, 210, "CÓDIGO", 6), (110, 210, "CANT.", 6), (140, 210, "UNID.", 6),
        (250, 210, "DESCRIPCIÓN", 6), (420, 210, "V. UNT.", 6), (470, 210, "DSCTO.", 6),
        (520, 210, "P. VENTA", 6),
        (110, 222, "1.00", 6), (140, 222, "NIU", 6),
        (165, 222, "RENTA MINIMA MENSUAL NOVIEMBRE/2026 LOCAL LC 105", 6),
        (420, 222, "10,352.86", 6), (470, 222, "0.00", 6), (520, 222, "10,352.86", 6),
        (60, 400, "/INCORPORADO AL REGIMEN DE BUENOS CONTRIBUYENTES", 6),
        (400, 400, "OP. GRAVADAS", 6), (470, 400, "S/", 6), (520, 400, "10,352.86", 6),
        (400, 410, "OP. INAFECTAS", 6), (470, 410, "S/", 6), (520, 410, "0.00", 6),
        (400, 420, "SUB-TOTAL", 6), (470, 420, "S/", 6), (520, 420, "10,352.86", 6),
        (400, 430, "I.G.V. 18%", 6), (470, 430, "S/", 6), (520, 430, "1,863.51", 6),
        (400, 440, "IMPORTE TOTAL", 6), (470, 440, "S/", 6), (520, 440, "12,216.37", 6),
        (60, 470, "SON: DOCE MIL DOSCIENTOS DIECISEIS CON 37/100 PEN", 6),
        (60, 480, "OPERACION SUJETA A DETRACCION", 6),
    ]
    return dibujar(lineas)


def real_plaza_salaverry():
    lineas = [
        (60, 60, "PAT. EN FID., D.LEG- N° 861, NO INS. EN LA", 10),
        (400, 60, "R.U.C. 20519398169", 10),
        (60, 72, "SMV, DIR.A INVERSIONISTAS INST. -", 10),
        (400, 82, "FACTURA ELECTRONICA", 10),
        (60, 84, "INTERPROPERTIES PERÚ", 10),
        (400, 104, "F001 N° 00382251", 10),
        (60, 130, "SEÑOR PERU FORUS S.A.", 6),
        (380, 130, "TIPO DE MONEDA : SOL", 6),
        (380, 145, "FECHA DE EMISIÓN : 10/12/2026", 6),
        (380, 155, "FECHA VENCIMIENTO : 20/12/2026", 6),
        (380, 165, "NRO. INTERNO : 4000390281", 6),
        (60, 185, "CÓDIGO CLIENTE", 6), (140, 185, "ZONA", 6), (180, 185, "NUMERO PEDIDO", 6),
        (260, 185, "ORDEN DE COMPRA", 6), (340, 185, "LOCAL COMERCIAL", 6),
        (430, 185, "CONDICIONES DE PAGO", 6),
        (60, 195, "2051481127", 6), (180, 195, "3900390645", 6), (345, 195, "LC-405", 6),
        (430, 195, "A 10 Dias", 6),
        (60, 215, "CÓDIGO", 6), (150, 215, "DESCRIPCIÓN DEL ARTÍCULO", 6), (330, 215, "CANTIDAD", 6),
        (380, 215, "VALOR DE VENTA UNITARIO", 6), (460, 215, "VALOR DE DESCUENTO", 6),
        (530, 215, "VALOR DE VENTA TOTAL", 6),
        (60, 227, "90000251", 6), (110, 227, "RENTA VARIABLE Real Plaza Salaverry", 6),
        (340, 227, "1", 6), (390, 227, "6,055.56", 6), (470, 227, "0.00", 6), (530, 227, "6,055.56", 6),
        (110, 237, "NOVIEMBRE 2026 - RENTA VARIABLE - %RV: 8.50 - VTAS: 328609.16 .", 6),
        (60, 260, "OPERACION SUJETA AL SPOT CTA. BCO. DE LA NACION EN M.N. N° 00068121124 10.00%", 6),
        (60, 270, "SIETE MIL CIENTO CUARENTA Y CINCO Y 56/100 SOLES", 6),
        (400, 420, "OP. GRAVADA", 6), (480, 420, "S/", 6), (520, 420, "6,055.56", 6),
        (400, 430, "I.G.V. 18%", 6), (480, 430, "S/", 6), (520, 430, "1,090.00", 6),
        (400, 440, "IMPORTE TOTAL", 6), (480, 440, "S/", 6), (520, 440, "7,145.56", 6),
    ]
    return dibujar(lineas)


def _ancha_minka(emisor_1, emisor_2, ruc, numero, fecha, contrato, local, filas, gravadas, igv, total):
    """Formato de Minka y El Quinde: misma plantilla SAP."""
    lineas = [
        (60, 60, emisor_1, 12), (400, 60, f"R.U.C. {ruc}", 10),
        (60, 75, emisor_2, 8), (400, 82, "FACTURA ELECTRONICA", 10),
        (400, 104, numero, 10),
        (60, 130, f"FECHA : {fecha}", 6), (380, 130, f"N. CONTRATO : {contrato}", 6),
        (60, 140, "SEÑOR (ES) : PERU FORUS S.A.", 6), (380, 140, "R.U.C.: 20514811271", 6),
        (60, 150, "DIRECCIÓN : AMADOR MERINO REYNA NRO 267 INT. 1101 EDIFICIO", 6),
        (60, 160, f"LOCAL : {local}", 6),
        (80, 180, "Moneda", 6), (180, 180, "Fecha Venc.", 6), (280, 180, "Hecho Por", 6),
        (380, 180, "Revisado Por", 6), (480, 180, "Autorizado Por", 6),
        (80, 192, "SOL", 6), (180, 192, "2026-12-14", 6),
        (200, 210, "DESCRIPCIÓN", 6), (380, 210, "UM", 6), (410, 210, "CANT.", 6),
        (440, 210, "VALOR UNITARIO", 6), (500, 210, "DSCTO", 6), (530, 210, "VALOR NETO", 6),
    ]
    for indice, (texto, importe) in enumerate(filas):
        y = 222 + 9 * indice
        lineas += [(60, y, texto, 6), (380, y, "NIU", 6), (415, y, "1", 6),
                   (445, y, importe, 6), (500, y, "0.00", 6), (530, y, importe, 6)]
    y = 222 + 9 * len(filas) + 4
    lineas += [
        (60, y, "DE CONFORMIDAD CON EL DECRETO LEGISLATIVO 940 Y RES. SUNAT 183-2004, EL PRESENTE", 6),
        (60, y + 8, "SERVICIO ESTA AFECTO A LA DETRACCION DEL 10 %.", 6),
        (400, 440, "OP. GRAVADA", 6), (520, 440, gravadas, 6),
        (400, 450, "I.G.V.", 6), (520, 450, igv, 6),
        (400, 460, "IMPORTE TOTAL", 6), (520, 460, total, 6),
    ]
    return dibujar(lineas)


def minka():
    return _ancha_minka(
        "minka", "MULTIMERCADOS ZONALES SAC", "20421526258", "F001 N° 00036760", "04/12/2026",
        "0000000000578", "P03-A01-L120 COLUMBIA",
        [("RENTA MINIMA 01.12.2026 - 31.12.2026 LOCALES", "14,760.00"),
         ("RENTA MINIMA 01.12.2026 - 31.12.2026 LOCALES", "14,760.00")],
        "29,520.00", "5,313.60", "34,833.60",
    )


def el_quinde():
    return _ancha_minka(
        "INMOBILIARIA EL QUINDE S.A.C.", "EL QUINDE SHOPPING PLAZA ICA", "20512817999",
        "F001 N° 00040402", "04/12/2026", "0000000000779", "LC-149,LC-150 COLUMBIA",
        [("RENTA Y/O CONTRAPRESTACIÓN FIJA 01.12.2026 - 31.12.2026 LOCALES", "10,995.00"),
         ("CUOTA DE PROMOCIÓN 01.12.2026 - 31.12.2026 LOCALES", "2,199.00"),
         ("CUOTA DE MANTENIMIENTO 01.12.2026 - 31.12.2026 LOCALES", "2,199.00"),
         ("RENTA Y/O CONTRAPRESTACIÓN FIJA 01.12.2026 - 31.12.2026 LOCALES", "10,995.00")],
        "26,388.00", "4,749.84", "31,137.84",
    )


# Lo que el control tiene que sacar: (MES, Concepto, SOLES) por fila, en orden.
MODELOS = {
    "open_plaza_angamos": (open_plaza_angamos, {
        "# Factura": "F003-00013861", "Fecha": "12/11/2026",
        "filas": [("OCTUBRE", "AIRE ACONDICIONADO", 546.42), ("OCTUBRE", "ENERGIA", 692.23)],
    }),
    "open_plaza_piura": (open_plaza_piura, {
        "# Factura": "F006-00012430", "Fecha": "12/11/2026",
        "filas": [("OCTUBRE", "FONDO DE PROMOCIONES", 484.07), ("OCTUBRE", "ENERGIA", 620.56),
                  ("OCTUBRE", "AIRE ACONDICIONADO", 1364.09)],
    }),
    "mall_aventura": (mall_aventura, {
        "# Factura": "F002-00032592", "Fecha": "10/12/2026",
        "filas": [("DICIEMBRE", "RENTA MINIMA", 10292.99), ("DICIEMBRE", "RENTA MINIMA", 10292.99),
                  ("DICIEMBRE", "RENTA VARIABLE", 3233.80),
                  ("DICIEMBRE", "FONDO DE PROMOCIONES", 1591.39),
                  ("DICIEMBRE", "CONTRIBUCIONES", 484.66), ("DICIEMBRE", "GASTOS COMUNES", 2162.53),
                  ("DICIEMBRE", "COMISION DE ADMINISTRACION", 108.13),
                  ("DICIEMBRE", "COMISION DE ADMINISTRACION", 24.23),
                  ("DICIEMBRE", "ENERGIA", 944.50)],
    }),
    "american_group": (american_group, {
        "# Factura": "FT01-00001981", "Fecha": "06/11/2026", "Tienda": "LC 105",
        "filas": [("NOVIEMBRE", "RENTA MINIMA", 10352.86)],
    }),
    "real_plaza_salaverry": (real_plaza_salaverry, {
        "# Factura": "F001-00382251", "Fecha": "10/12/2026", "Tienda": "LC-405",
        "filas": [("NOVIEMBRE", "RENTA VARIABLE", 6055.56)],
    }),
    "minka": (minka, {
        "# Factura": "F001-00036760", "Fecha": "04/12/2026", "Tienda": "P03-A01-L120 COLUMBIA",
        "filas": [("DICIEMBRE", "RENTA MINIMA", 14760.00), ("DICIEMBRE", "RENTA MINIMA", 14760.00)],
    }),
    "el_quinde": (el_quinde, {
        "# Factura": "F001-00040402", "Fecha": "04/12/2026", "Tienda": "LC-149,LC-150 COLUMBIA",
        "filas": [("DICIEMBRE", "RENTA MINIMA", 10995.00),
                  ("DICIEMBRE", "FONDO DE PROMOCIONES", 2199.00),
                  ("DICIEMBRE", "MANTENIMIENTO", 2199.00),
                  ("DICIEMBRE", "RENTA MINIMA", 10995.00)],
    }),
}
