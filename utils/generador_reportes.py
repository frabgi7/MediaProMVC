
from html import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter


class GeneradorReportes:

    @staticmethod
    def generar_pdf_comprobante(detalle, ruta):
        """Genera un comprobante individual de gastos en PDF."""

        if not detalle:
            raise ValueError("No hay información para generar el PDF.")

        encabezado = detalle[0]

        documento = SimpleDocTemplate(
            ruta,
            pagesize=letter,
            rightMargin=1.5 * cm,
            leftMargin=1.5 * cm,
            topMargin=1.5 * cm,
            bottomMargin=1.5 * cm
        )

        estilos = getSampleStyleSheet()

        estilo_empresa = ParagraphStyle(
            "Empresa",
            parent=estilos["Title"],
            alignment=TA_CENTER,
            fontSize=18,
            textColor=colors.HexColor("#17365D"),
            spaceAfter=5
        )

        estilo_subtitulo = ParagraphStyle(
            "Subtitulo",
            parent=estilos["Normal"],
            alignment=TA_CENTER,
            fontSize=10,
            spaceAfter=15
        )

        elementos = []

        elementos.append(
            Paragraph("IMÁGENES CREATIVAS S.A.", estilo_empresa)
        )

        elementos.append(
            Paragraph("Productora Audiovisual", estilo_subtitulo)
        )

        elementos.append(
            Paragraph("<b>COMPROBANTE DE GASTOS</b>", estilos["Heading2"])
        )

        elementos.append(Spacer(1, 10))

        datos_generales = [
            ["Identificador:", str(encabezado.get("id_comprobante", ""))],
            ["Fecha:", str(encabezado.get("fecha", ""))],
            ["Producción:", str(encabezado.get("produccion", ""))],
            ["Plan de rodaje:", str(encabezado.get("cod_plan", ""))],
            ["Código responsable:", str(encabezado.get("cod_personal", ""))]
        ]

        tabla_general = Table(
            datos_generales,
            colWidths=[4 * cm, 12 * cm]
        )

        tabla_general.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#D9EAF7")),
            ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 7),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
        ]))

        elementos.append(tabla_general)
        elementos.append(Spacer(1, 20))

        elementos.append(
            Paragraph("DETALLE DE GASTOS", estilos["Heading3"])
        )

        datos_detalle = [
            ["Concepto", "Cantidad", "Precio unitario", "Subtotal"]
        ]

        for item in detalle:
            datos_detalle.append([
                str(item.get("concepto", "")),
                str(item.get("cantidad", 0)),
                f"$ {float(item.get('precio_unitario', 0)):,.2f}",
                f"$ {float(item.get('subtotal', 0)):,.2f}"
            ])

        tabla_detalle = Table(
            datos_detalle,
            colWidths=[7 * cm, 2 * cm, 3.5 * cm, 3.5 * cm],
            repeatRows=1
        )

        tabla_detalle.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17365D")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
            ("PADDING", (0, 0), (-1, -1), 7),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
        ]))

        elementos.append(tabla_detalle)
        elementos.append(Spacer(1, 20))

        subtotal = float(encabezado.get("subtotal_comprobante", 0))
        total = float(encabezado.get("total_comprobante", 0))

        datos_totales = [
            ["Subtotal:", f"$ {subtotal:,.2f}"],
            ["TOTAL:", f"$ {total:,.2f}"]
        ]

        tabla_totales = Table(
            datos_totales,
            colWidths=[11 * cm, 5 * cm]
        )

        tabla_totales.setStyle(TableStyle([
            ("ALIGN", (1, 0), (1, -1), "RIGHT"),
            ("FONTNAME", (0, 0), (-1, -1), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 11),
            ("BACKGROUND", (0, 1), (-1, 1), colors.HexColor("#D9EAF7")),
            ("LINEABOVE", (0, 1), (-1, 1), 1, colors.HexColor("#17365D")),
            ("PADDING", (0, 0), (-1, -1), 8)
        ]))

        elementos.append(tabla_totales)
        elementos.append(Spacer(1, 30))

        elementos.append(
            Paragraph(
                "Documento generado por el sistema MediaPro.",
                estilos["Italic"]
            )
        )

        documento.build(elementos)

    @staticmethod
    def generar_excel_comprobantes(comprobantes, fecha_inicio, fecha_fin, ruta):
        """Genera un reporte de comprobantes en formato Excel."""

        libro = Workbook()
        hoja = libro.active
        hoja.title = "Comprobantes"

        hoja.merge_cells("A1:H1")
        hoja["A1"] = "IMÁGENES CREATIVAS S.A."
        hoja["A1"].font = Font(
            bold=True,
            size=16,
            color="FFFFFF"
        )
        hoja["A1"].fill = PatternFill(
            "solid",
            fgColor="17365D"
        )
        hoja["A1"].alignment = Alignment(
            horizontal="center"
        )

        hoja.merge_cells("A2:H2")
        hoja["A2"] = "REPORTE DE COMPROBANTES DE GASTOS"
        hoja["A2"].font = Font(bold=True, size=12)
        hoja["A2"].alignment = Alignment(horizontal="center")

        hoja.merge_cells("A3:H3")
        hoja["A3"] = (
            f"Periodo: {fecha_inicio} hasta {fecha_fin}"
        )
        hoja["A3"].alignment = Alignment(horizontal="center")

        encabezados = [
            "ID comprobante",
            "Fecha",
            "Código producción",
            "Producción",
            "Código plan",
            "Código responsable",
            "Subtotal",
            "Total"
        ]

        fila_encabezados = 5

        for columna, titulo in enumerate(encabezados, start=1):
            celda = hoja.cell(
                row=fila_encabezados,
                column=columna,
                value=titulo
            )

            celda.font = Font(bold=True, color="FFFFFF")
            celda.fill = PatternFill(
                "solid",
                fgColor="17365D"
            )
            celda.alignment = Alignment(
                horizontal="center",
                vertical="center"
            )

        fila = 6

        for comprobante in comprobantes:
            valores = [
                comprobante.get("id_comprobante"),
                str(comprobante.get("fecha", "")),
                comprobante.get("cod_produccion"),
                comprobante.get("produccion"),
                comprobante.get("cod_plan"),
                comprobante.get("cod_personal"),
                float(comprobante.get("subtotal", 0)),
                float(comprobante.get("total", 0))
            ]

            for columna, valor in enumerate(valores, start=1):
                hoja.cell(
                    row=fila,
                    column=columna,
                    value=valor
                )

            hoja.cell(row=fila, column=7).number_format = '$ #,##0.00'
            hoja.cell(row=fila, column=8).number_format = '$ #,##0.00'

            fila += 1

        if comprobantes:
            ultima_fila = fila - 1

            hoja.auto_filter.ref = f"A5:H{ultima_fila}"

            hoja.cell(
                row=fila + 1,
                column=7,
                value="TOTAL GENERAL:"
            ).font = Font(bold=True)

            celda_total = hoja.cell(
                row=fila + 1,
                column=8,
                value=f"=SUM(H6:H{ultima_fila})"
            )

            celda_total.font = Font(bold=True)
            celda_total.number_format = '$ #,##0.00'

        else:
            hoja["A6"] = "No hay comprobantes en el periodo consultado."

        hoja.freeze_panes = "A6"

        anchos = {
            "A": 17,
            "B": 15,
            "C": 18,
            "D": 30,
            "E": 15,
            "F": 20,
            "G": 18,
            "H": 18
        }

        for columna, ancho in anchos.items():
            hoja.column_dimensions[columna].width = ancho

        for fila_celdas in hoja.iter_rows():
            for celda in fila_celdas:
                celda.alignment = Alignment(
                    vertical="center",
                    wrap_text=True
                )

        libro.save(ruta)
