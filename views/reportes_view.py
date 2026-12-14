
class ReportesView:
    """Vista de consola para el módulo de comprobantes y reportes."""

    @staticmethod
    def mostrar_menu():
        print("\n" + "=" * 50)
        print("       MÓDULO DE COMPROBANTES Y REPORTES")
        print("=" * 50)
        print("1. Generar comprobante individual en PDF")
        print("2. Generar reporte de comprobantes en Excel")
        print("3. Consultar comprobantes por rango de fechas")
        print("4. Consultar detalle de un comprobante")
        print("0. Volver al menú principal")
        print("=" * 50)

        return input("Seleccione una opción: ").strip()

    @staticmethod
    def solicitar_id_comprobante():
        valor = input("Ingrese el ID del comprobante: ").strip()

        if not valor.isdigit() or int(valor) <= 0:
            raise ValueError(
                "El ID debe ser un número entero positivo."
            )

        return int(valor)

    @staticmethod
    def solicitar_fechas():
        from datetime import datetime

        fecha_inicio = input(
            "Ingrese la fecha inicial (AAAA-MM-DD): "
        ).strip()

        fecha_fin = input(
            "Ingrese la fecha final (AAAA-MM-DD): "
        ).strip()

        try:
            datetime.strptime(fecha_inicio, "%Y-%m-%d")
            datetime.strptime(fecha_fin, "%Y-%m-%d")
        except ValueError:
            raise ValueError(
                "Formato de fecha inválido. Use AAAA-MM-DD."
            )

        if fecha_inicio > fecha_fin:
            raise ValueError(
                "La fecha inicial no puede ser posterior a la final."
            )

        return fecha_inicio, fecha_fin

    @staticmethod
    def mostrar_comprobantes(comprobantes):
        print("\n" + "=" * 110)
        print("                  COMPROBANTES REGISTRADOS")
        print("=" * 110)

        if not comprobantes:
            print("No se encontraron comprobantes en ese periodo.")
            return

        for comprobante in comprobantes:
            print(
                f"\nID: {comprobante.get('id_comprobante')} | "
                f"Fecha: {comprobante.get('fecha')} | "
                f"Producción: {comprobante.get('produccion')}"
            )
            print(
                f"Plan: {comprobante.get('cod_plan')} | "
                f"Responsable: {comprobante.get('responsable')}"
            )
            print(
                f"Subtotal: ${float(comprobante.get('subtotal', 0)):,.2f} | "
                f"Total: ${float(comprobante.get('total', 0)):,.2f}"
            )
            print(f"Estado: {comprobante.get('estado')}")
            print("-" * 110)

    @staticmethod
    def mostrar_detalle(detalle):
        print("\n" + "=" * 90)
        print("                  DETALLE DEL COMPROBANTE")
        print("=" * 90)

        if not detalle:
            print("No se encontró información para ese comprobante.")
            return

        encabezado = detalle[0]

        print(f"Comprobante: {encabezado.get('id_comprobante')}")
        print(f"Fecha: {encabezado.get('fecha')}")
        print(f"Producción: {encabezado.get('produccion')}")
        print(f"Plan de rodaje: {encabezado.get('cod_plan')}")
        print(f"Código responsable: {encabezado.get('cod_personal')}")

        print("\nDETALLE DE GASTOS")
        print("-" * 90)

        for item in detalle:
            print(
                f"Concepto: {item.get('concepto')} | "
                f"Cantidad: {item.get('cantidad')} | "
                f"Precio unitario: ${float(item.get('precio_unitario', 0)):,.2f} | "
                f"Subtotal: ${float(item.get('subtotal', 0)):,.2f}"
            )

        print("-" * 90)
        print(
            f"Subtotal: "
            f"${float(encabezado.get('subtotal_comprobante', 0)):,.2f}"
        )
        print(
            f"TOTAL: "
            f"${float(encabezado.get('total_comprobante', 0)):,.2f}"
        )

    @staticmethod
    def mostrar_mensaje(mensaje):
        print(f"\n{mensaje}")

    @staticmethod
    def pausar():
        input("\nPresione ENTER para continuar...")
