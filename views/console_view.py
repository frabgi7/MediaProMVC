
class ConsoleView:

    def mostrar_mensaje(self, mensaje):
        print(f"\n{mensaje}")

    def mostrar_error(self, mensaje):
        print(f"\n[ERROR] {mensaje}")

    def mostrar_exito(self, mensaje):
        print(f"\n[ÉXITO] {mensaje}")

    def solicitar_dato(self, mensaje):
        return input(f"{mensaje}: ").strip()

    def solicitar_decimal(self, mensaje):
        while True:
            try:
                valor = input(f"{mensaje}: ").strip().replace(",", ".")
                return float(valor)
            except ValueError:
                print("Ingrese un número válido.")

    def mostrar_menu_principal(self):
        print("\n========================================")
        print("           SISTEMA MEDIAPRO MVC")
        print("========================================")
        print("1. Gestionar producciones")
        print("2. Gestionar localizaciones")
        print("3. Gestionar personal")
        print("4. Gestionar equipos técnicos")
        print("5. Gestionar talentos")
        print("6. Gestionar escenas")
        print("7. Gestionar planes de rodaje")
        print("0. Salir")
        print("========================================")
        return input("Seleccione una opción: ").strip()

    def mostrar_menu_crud(self, nombre):
        print(f"\n========== GESTIONAR {nombre.upper()} ==========")
        print("1. Listar registros")
        print("2. Consultar registro por ID")
        print("3. Buscar registros")
        print("4. Insertar registro")
        print("5. Actualizar registro")
        print("6. Eliminar registro")
        print("0. Volver al menú principal")
        print("========================================")
        return input("Seleccione una opción: ").strip()

    def mostrar_registros(self, registros):
        print("\n========== REGISTROS ==========")

        if not registros:
            print("No hay registros para mostrar.")
            return

        for registro in registros:
            print("----------------------------------------")
            for campo, valor in registro.items():
                print(f"{campo}: {valor}")

    def mostrar_resultado(self, resultado):
        if not isinstance(resultado, dict):
            self.mostrar_error("La respuesta del sistema no es válida.")
            return

        if resultado.get("exito"):
            datos = resultado.get("datos", [])
            parametros = resultado.get("parametros", ())

            if datos:
                self.mostrar_registros(datos)
            elif parametros:
                print("\n[ÉXITO] Operación realizada correctamente.")
                for indice, valor in enumerate(parametros):
                    if indice == 0 and valor is not None:
                        print("----------------------------------------")
                        print(f"Resultado: {valor}")
            else:
                self.mostrar_exito("Operación realizada correctamente.")
        else:
            self.mostrar_error(
                resultado.get(
                    "mensaje",
                    "No fue posible completar la operación."
                )
            )

    def solicitar_identificador(self):
        while True:
            identificador = input("Ingrese el identificador: ").strip()

            if identificador:
                return identificador

            print("El identificador no puede estar vacío.")

    def confirmar_eliminacion(self):
        respuesta = input(
            "¿Está seguro de eliminar este registro? (S/N): "
        ).strip().upper()
        return respuesta == "S"

    def pausar(self):
        input("\nPresione ENTER para continuar...")

    # ==========================================
    # PRODUCCIONES
    # ==========================================

    def solicitar_datos_nueva_produccion(self):
        print("\n========== DATOS DE LA PRODUCCIÓN ==========")

        titulo = self.solicitar_dato("Título")
        tipo = self.solicitar_dato("Tipo")
        genero = self.solicitar_dato("Género")
        cliente = self.solicitar_dato("Cliente financiador")
        director = self.solicitar_dato("Director")
        productor = self.solicitar_dato("Productor ejecutivo")
        presupuesto = self.solicitar_decimal("Presupuesto")
        fecha = self.solicitar_dato("Fecha de inicio (AAAA-MM-DD)")
        duracion = self.solicitar_dato("Duración")
        etapa = self.solicitar_dato("Etapa")
        estado = self.solicitar_dato("Estado")

        return (
            titulo, tipo, genero, cliente, director, productor,
            presupuesto, fecha, duracion, etapa, estado
        )

    def solicitar_datos_actualizar_produccion(self):
        identificador = self.solicitar_identificador()
        campos = self.solicitar_datos_nueva_produccion()
        return (identificador,) + campos

    # ==========================================
    # LOCALIZACIONES
    # ==========================================

    def solicitar_datos_nueva_localizacion(self):
        print("\n========== DATOS DE LA LOCALIZACIÓN ==========")

        nombre = self.solicitar_dato("Nombre")
        direccion = self.solicitar_dato("Dirección")
        coordenadas = self.solicitar_dato("Coordenadas")
        tipo = self.solicitar_dato("Tipo")
        propietario = self.solicitar_dato("Propietario")
        caracteristicas = self.solicitar_dato("Características")
        permisos = self.solicitar_dato("Permisos necesarios")
        costo = self.solicitar_decimal("Costo")
        limitaciones = self.solicitar_dato("Limitaciones de uso")
        facilidades = self.solicitar_dato("Facilidades")
        accesibilidad = self.solicitar_dato("Accesibilidad")

        return (
            nombre, direccion, coordenadas, tipo, propietario,
            caracteristicas, permisos, costo, limitaciones,
            facilidades, accesibilidad
        )

    def solicitar_datos_actualizar_localizacion(self):
        identificador = self.solicitar_identificador()
        campos = self.solicitar_datos_nueva_localizacion()
        return (identificador,) + campos

    # ==========================================
    # PERSONAL
    # ==========================================

    def solicitar_datos_nuevo_personal(self):
        print("\n========== DATOS DEL PERSONAL ==========")

        nombres = self.solicitar_dato("Nombres")
        apellidos = self.solicitar_dato("Apellidos")
        especialidad = self.solicitar_dato("Especialidad")
        experiencia = self.solicitar_dato("Experiencia previa")
        portfolio = self.solicitar_dato("Portfolio")
        disponibilidad = self.solicitar_dato("Disponibilidad")
        tarifa = self.solicitar_decimal("Tarifa diaria")
        contacto = self.solicitar_dato("Contacto")

        return (
            nombres, apellidos, especialidad, experiencia,
            portfolio, disponibilidad, tarifa, contacto
        )

    def solicitar_datos_actualizar_personal(self):
        identificador = self.solicitar_identificador()
        campos = self.solicitar_datos_nuevo_personal()
        return (identificador,) + campos

    # ==========================================
    # EQUIPOS TÉCNICOS
    # ==========================================

    def solicitar_campos_equipo(self):
        print("\n========== DATOS DEL EQUIPO TÉCNICO ==========")

        num_inventario = self.solicitar_dato("Número de inventario")
        categoria = self.solicitar_dato("Categoría")
        marca = self.solicitar_dato("Marca")
        modelo = self.solicitar_dato("Modelo")
        caracteristicas = self.solicitar_dato("Características técnicas")
        fecha_adquisicion = self.solicitar_dato(
            "Fecha de adquisición (AAAA-MM-DD)"
        )
        valor = self.solicitar_decimal("Valor")
        estado = self.solicitar_dato("Estado")
        disponibilidad = self.solicitar_dato("Disponibilidad")
        seguro = self.solicitar_dato("Seguro")
        mantenimientos = self.solicitar_dato(
            "Mantenimientos programados (AAAA-MM-DD)"
        )

        if not num_inventario or not categoria:
            raise ValueError(
                "El número de inventario y la categoría son obligatorios."
            )

        return (
            num_inventario, categoria, marca, modelo,
            caracteristicas, fecha_adquisicion, valor,
            estado, disponibilidad, seguro, mantenimientos
        )

    def solicitar_datos_nuevo_equipo(self):
        return self.solicitar_campos_equipo()

    def solicitar_datos_actualizar_equipo(self):
        identificador = self.solicitar_identificador()
        campos = self.solicitar_campos_equipo()
        return (identificador,) + campos[1:]

    # ==========================================
    # TALENTOS
    # ==========================================

    def solicitar_campos_talento(self):
        print("\n========== DATOS DEL TALENTO ==========")

        nombres = self.solicitar_dato("Nombres")
        apellidos = self.solicitar_dato("Apellidos")
        documento = self.solicitar_dato("Documento de identidad")
        fecha_nacimiento = self.solicitar_dato(
            "Fecha de nacimiento (AAAA-MM-DD)"
        )
        representante = self.solicitar_dato("Representante")
        caracteristicas = self.solicitar_dato("Características físicas")
        habilidades = self.solicitar_dato("Habilidades especiales")
        trabajos = self.solicitar_dato("Trabajos previos")
        disponibilidad = self.solicitar_dato("Disponibilidad")
        categoria = self.solicitar_dato("Categoría sindical")
        cache = self.solicitar_decimal("Caché")
        fotografia = self.solicitar_dato("Ruta de fotografía")

        if not nombres or not apellidos or not documento:
            raise ValueError(
                "Nombres, apellidos y documento de identidad son obligatorios."
            )

        return (
            nombres, apellidos, documento, fecha_nacimiento,
            representante, caracteristicas, habilidades, trabajos,
            disponibilidad, categoria, cache, fotografia
        )

    def solicitar_datos_nuevo_talento(self):
        return self.solicitar_campos_talento()

    def solicitar_datos_actualizar_talento(self):
        identificador = self.solicitar_identificador()
        campos = self.solicitar_campos_talento()
        return (identificador,) + campos

    # ==========================================
    # ESCENAS
    # ==========================================

    def solicitar_campos_escena(self):
        print("\n========== DATOS DE LA ESCENA ==========")

        num_escena = self.solicitar_dato("Número de escena")
        cod_produccion = self.solicitar_dato("Código de producción")
        cod_localizacion = self.solicitar_dato("Código de localización")
        guion_asociado = self.solicitar_dato("Guion asociado")
        descripcion = self.solicitar_dato("Descripción")
        personajes = self.solicitar_dato("Personajes involucrados")
        tiempo = self.solicitar_dato("Tiempo estimado (HH:MM:SS)")
        complejidad = self.solicitar_dato("Complejidad técnica")
        necesidades = self.solicitar_dato("Necesidades especiales")
        estado = self.solicitar_dato("Estado")

        if not num_escena or not cod_produccion:
            raise ValueError(
                "El número de escena y el código de producción son obligatorios."
            )

        return (
            num_escena, cod_produccion, cod_localizacion,
            guion_asociado, descripcion, personajes, tiempo,
            complejidad, necesidades, estado
        )

    def solicitar_datos_nueva_escena(self):
        return self.solicitar_campos_escena()

    def solicitar_datos_actualizar_escena(self):
        identificador = self.solicitar_identificador()
        campos = self.solicitar_campos_escena()
        return (identificador,) + campos

    # ==========================================
    # PLANES DE RODAJE
    # ==========================================

    def solicitar_campos_plan_rodaje(self):
        print("\n========== DATOS DEL PLAN DE RODAJE ==========")

        cod_produccion = self.solicitar_dato("Código de producción")
        cod_localizacion = self.solicitar_dato("Código de localización")
        dia_rodaje = self.solicitar_dato("Día de rodaje")
        fecha = self.solicitar_dato("Fecha (AAAA-MM-DD)")
        horario_inicio = self.solicitar_dato("Horario de inicio (HH:MM:SS)")
        horario_fin = self.solicitar_dato("Horario de fin (HH:MM:SS)")
        escenas = self.solicitar_dato("Escenas programadas")
        personajes = self.solicitar_dato("Personajes requeridos")
        equipo = self.solicitar_dato("Equipo técnico asignado")
        equipamiento = self.solicitar_dato("Equipamiento necesario")
        requerimientos = self.solicitar_dato("Requerimientos especiales")
        contingencia = self.solicitar_dato("Plan de contingencia")

        if not cod_produccion or not cod_localizacion or not dia_rodaje or not fecha:
            raise ValueError(
                "Producción, localización, día de rodaje y fecha son obligatorios."
            )

        return (
            cod_produccion,
            cod_localizacion,
            dia_rodaje,
            fecha,
            horario_inicio,
            horario_fin,
            escenas,
            personajes,
            equipo,
            equipamiento,
            requerimientos,
            contingencia
        )

    def solicitar_datos_nuevo_plan_rodaje(self):
        return self.solicitar_campos_plan_rodaje()

    def solicitar_datos_actualizar_plan_rodaje(self):
        identificador = self.solicitar_identificador()
        campos = self.solicitar_campos_plan_rodaje()
        return (identificador,) + campos
