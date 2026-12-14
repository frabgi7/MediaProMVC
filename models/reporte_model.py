
from models.database import Database


class ReporteModel:

    @staticmethod
    def obtener_detalle_comprobante(id_comprobante):
        """
        Obtiene los datos de un comprobante mediante
        el procedimiento almacenado correspondiente.
        """

        if not str(id_comprobante).isdigit():
            raise ValueError("El ID del comprobante debe ser numérico.")

        resultado = Database.ejecutar_procedimiento(
            "sp_ObtenerDetalleComprobanteGastos",
            (int(id_comprobante),)
        )

        return resultado.get("datos", [])

    @staticmethod
    def consultar_comprobantes_por_fechas(fecha_inicio, fecha_fin):
        """
        Consulta los comprobantes registrados dentro
        de un rango de fechas.
        """

        if not fecha_inicio or not fecha_fin:
            raise ValueError("Debe ingresar ambas fechas.")

        if fecha_inicio > fecha_fin:
            raise ValueError(
                "La fecha inicial no puede ser posterior a la final."
            )

        resultado = Database.ejecutar_procedimiento(
            "sp_ConsultarComprobantesGastos",
            (fecha_inicio, fecha_fin)
        )

        return resultado.get("datos", [])
