
from tkinter import filedialog

from models.reporte_model import ReporteModel
from utils.generador_reportes import GeneradorReportes


class ReporteController:
    """Controlador para consultas y generación de reportes."""

    @staticmethod
    def generar_pdf_comprobante(id_comprobante):

        detalle = ReporteModel.obtener_detalle_comprobante(
            id_comprobante
        )

        if not detalle:
            raise ValueError(
                "No se encontró el comprobante solicitado."
            )

        ruta = filedialog.asksaveasfilename(
            title="Guardar comprobante PDF",
            defaultextension=".pdf",
            filetypes=[
                ("Archivo PDF", "*.pdf")
            ],
            initialfile=f"comprobante_{id_comprobante}.pdf"
        )

        if not ruta:
            return "Operación cancelada. No se generó el PDF."

        GeneradorReportes.generar_pdf_comprobante(
            detalle,
            ruta
        )

        return f"PDF generado correctamente:\n{ruta}"

    @staticmethod
    def generar_excel_comprobantes(fecha_inicio, fecha_fin):

        comprobantes = (
            ReporteModel.consultar_comprobantes_por_fechas(
                fecha_inicio,
                fecha_fin
            )
        )

        ruta = filedialog.asksaveasfilename(
            title="Guardar reporte Excel",
            defaultextension=".xlsx",
            filetypes=[
                ("Archivo Excel", "*.xlsx")
            ],
            initialfile="reporte_comprobantes.xlsx"
        )

        if not ruta:
            return "Operación cancelada. No se generó el Excel."

        GeneradorReportes.generar_excel_comprobantes(
            comprobantes,
            fecha_inicio,
            fecha_fin,
            ruta
        )

        return (
            f"Excel generado correctamente:\n{ruta}\n"
            f"Comprobantes incluidos: {len(comprobantes)}"
        )

    @staticmethod
    def consultar_comprobantes(fecha_inicio, fecha_fin):

        return ReporteModel.consultar_comprobantes_por_fechas(
            fecha_inicio,
            fecha_fin
        )

    @staticmethod
    def consultar_detalle(id_comprobante):

        return ReporteModel.obtener_detalle_comprobante(
            id_comprobante
        )
