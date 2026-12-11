-- ============================================================
-- TALLER MEDIAPRO: 5 TRIGGERS Y 5 FUNCIONES
-- Base de datos: imagenes_creativas
-- Compatible con MySQL 8.x / HeidiSQL
--
-- IMPORTANTE:
-- 1. Selecciona la base imagenes_creativas antes de ejecutar.
-- 2. Este script NO elimina ni recrea la base de datos.
-- 3. Las tablas auxiliares se crean con IF NOT EXISTS.
-- 4. Si ya existen objetos con estos nombres, se reemplazan las
--    funciones y triggers de este taller.
-- ============================================================

USE imagenes_creativas;

-- ------------------------------------------------------------
-- A. TABLAS AUXILIARES NECESARIAS PARA REGISTRAR RELACIONES
--    QUE EN EL MODELO ORIGINAL ESTAN GUARDADAS COMO TEXTO
-- ------------------------------------------------------------

CREATE TABLE IF NOT EXISTS asignacion_equipo (
    id_asignacion INT AUTO_INCREMENT PRIMARY KEY,
    num_inventario VARCHAR(30) NOT NULL,
    cod_plan INT NOT NULL,
    fecha_inicio DATE NOT NULL,
    fecha_fin DATE NOT NULL,
    costo_diario DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    estado VARCHAR(20) NOT NULL DEFAULT 'asignado',
    CONSTRAINT fk_asig_equipo_equipo
        FOREIGN KEY (num_inventario)
        REFERENCES equipo_tecnico(num_inventario),
    CONSTRAINT fk_asig_equipo_plan
        FOREIGN KEY (cod_plan)
        REFERENCES plan_rodaje(cod_plan),
    CONSTRAINT chk_asig_equipo_fechas
        CHECK (fecha_fin >= fecha_inicio)
);

CREATE TABLE IF NOT EXISTS asignacion_personal (
    id_asignacion INT AUTO_INCREMENT PRIMARY KEY,
    cod_personal INT NOT NULL,
    cod_plan INT NOT NULL,
    fecha_inicio DATE NOT NULL,
    fecha_fin DATE NOT NULL,
    estado VARCHAR(20) NOT NULL DEFAULT 'asignado',
    CONSTRAINT fk_asig_personal_personal
        FOREIGN KEY (cod_personal)
        REFERENCES personal(cod_personal),
    CONSTRAINT fk_asig_personal_plan
        FOREIGN KEY (cod_plan)
        REFERENCES plan_rodaje(cod_plan),
    CONSTRAINT chk_asig_personal_fechas
        CHECK (fecha_fin >= fecha_inicio)
);

CREATE TABLE IF NOT EXISTS gastos_produccion (
    id_gasto INT AUTO_INCREMENT PRIMARY KEY,
    cod_produccion INT NOT NULL,
    cod_plan INT NULL,
    concepto VARCHAR(150) NOT NULL,
    monto DECIMAL(12,2) NOT NULL,
    fecha_gasto DATE NOT NULL,
    observaciones VARCHAR(255) NULL,
    CONSTRAINT fk_gasto_produccion
        FOREIGN KEY (cod_produccion)
        REFERENCES produccion(cod_produccion),
    CONSTRAINT fk_gasto_plan
        FOREIGN KEY (cod_plan)
        REFERENCES plan_rodaje(cod_plan),
    CONSTRAINT chk_gasto_monto CHECK (monto >= 0)
);

CREATE TABLE IF NOT EXISTS historial_localizacion (
    id_historial INT AUTO_INCREMENT PRIMARY KEY,
    cod_localizacion INT NOT NULL,
    cod_produccion INT NOT NULL,
    cod_plan INT NOT NULL,
    fecha_uso DATE NOT NULL,
    fecha_registro TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    detalle VARCHAR(255) NOT NULL,
    CONSTRAINT fk_hist_localizacion
        FOREIGN KEY (cod_localizacion)
        REFERENCES localizaciones(cod_localizacion),
    CONSTRAINT fk_hist_produccion
        FOREIGN KEY (cod_produccion)
        REFERENCES produccion(cod_produccion),
    CONSTRAINT fk_hist_plan
        FOREIGN KEY (cod_plan)
        REFERENCES plan_rodaje(cod_plan)
);

CREATE TABLE IF NOT EXISTS historial_versiones_material (
    id_historial_version INT AUTO_INCREMENT PRIMARY KEY,
    cod_proceso INT NOT NULL,
    cod_produccion INT NOT NULL,
    version_anterior VARCHAR(100) NULL,
    version_nueva VARCHAR(100) NULL,
    fecha_cambio TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_hist_version_proceso
        FOREIGN KEY (cod_proceso)
        REFERENCES postproduccion(cod_proceso),
    CONSTRAINT fk_hist_version_produccion
        FOREIGN KEY (cod_produccion)
        REFERENCES produccion(cod_produccion)
);

-- ------------------------------------------------------------
-- B. ELIMINAR SOLO LOS TRIGGERS Y FUNCIONES DE ESTE TALLER
-- ------------------------------------------------------------

DROP TRIGGER IF EXISTS TR_ActualizarDisponibilidadEquipos_AI;
DROP TRIGGER IF EXISTS TR_ActualizarDisponibilidadEquipos_AU;
DROP TRIGGER IF EXISTS TR_ActualizarDisponibilidadEquipos_AD;
DROP TRIGGER IF EXISTS TR_VerificarPresupuestoProduccion_BI;
DROP TRIGGER IF EXISTS TR_VerificarPresupuestoProduccion_BU;
DROP TRIGGER IF EXISTS TR_RegistrarHistorialLocalizacion_AI;
DROP TRIGGER IF EXISTS TR_RegistrarHistorialLocalizacion_AU;
DROP TRIGGER IF EXISTS TR_ActualizarEstadoProduccion_AI;
DROP TRIGGER IF EXISTS TR_ActualizarEstadoProduccion_AU;
DROP TRIGGER IF EXISTS TR_ControlarVersionesMaterial_AU;

DROP FUNCTION IF EXISTS FN_CalcularPresupuestoEscena;
DROP FUNCTION IF EXISTS FN_ObtenerEquiposTecnicosDisponibles;
DROP FUNCTION IF EXISTS FN_EstimarTiempoPostproduccion;
DROP FUNCTION IF EXISTS FN_CalcularCostosDiarios;
DROP FUNCTION IF EXISTS FN_VerificarPermisosLocalizacion;

DELIMITER $$

-- ============================================================
-- TRIGGER 1: Actualizar disponibilidad de equipos técnicos
-- Cambia la disponibilidad al asignar, modificar o retirar equipo.
-- ============================================================

CREATE TRIGGER TR_ActualizarDisponibilidadEquipos_AI
AFTER INSERT ON asignacion_equipo
FOR EACH ROW
BEGIN
    IF NEW.estado = 'asignado'
       AND CURRENT_DATE BETWEEN NEW.fecha_inicio AND NEW.fecha_fin THEN
        UPDATE equipo_tecnico
        SET disponibilidad = 'en uso'
        WHERE num_inventario = NEW.num_inventario;
    END IF;
END$$

CREATE TRIGGER TR_ActualizarDisponibilidadEquipos_AU
AFTER UPDATE ON asignacion_equipo
FOR EACH ROW
BEGIN
    IF OLD.num_inventario <> NEW.num_inventario THEN
        IF NOT EXISTS (
            SELECT 1
            FROM asignacion_equipo ae
            WHERE ae.num_inventario = OLD.num_inventario
              AND ae.estado = 'asignado'
              AND CURRENT_DATE BETWEEN ae.fecha_inicio AND ae.fecha_fin
        ) THEN
            UPDATE equipo_tecnico
            SET disponibilidad = 'disponible'
            WHERE num_inventario = OLD.num_inventario;
        END IF;
    END IF;

    IF NEW.estado = 'asignado'
       AND CURRENT_DATE BETWEEN NEW.fecha_inicio AND NEW.fecha_fin THEN
        UPDATE equipo_tecnico
        SET disponibilidad = 'en uso'
        WHERE num_inventario = NEW.num_inventario;
    ELSEIF NOT EXISTS (
        SELECT 1
        FROM asignacion_equipo ae
        WHERE ae.num_inventario = NEW.num_inventario
          AND ae.estado = 'asignado'
          AND CURRENT_DATE BETWEEN ae.fecha_inicio AND ae.fecha_fin
    ) THEN
        UPDATE equipo_tecnico
        SET disponibilidad = 'disponible'
        WHERE num_inventario = NEW.num_inventario;
    END IF;
END$$

CREATE TRIGGER TR_ActualizarDisponibilidadEquipos_AD
AFTER DELETE ON asignacion_equipo
FOR EACH ROW
BEGIN
    IF NOT EXISTS (
        SELECT 1
        FROM asignacion_equipo ae
        WHERE ae.num_inventario = OLD.num_inventario
          AND ae.estado = 'asignado'
          AND CURRENT_DATE BETWEEN ae.fecha_inicio AND ae.fecha_fin
    ) THEN
        UPDATE equipo_tecnico
        SET disponibilidad = 'disponible'
        WHERE num_inventario = OLD.num_inventario;
    END IF;
END$$

-- ============================================================
-- TRIGGER 2: Verificar que los gastos no superen el presupuesto
-- Rechaza INSERT/UPDATE si el total excede el presupuesto asignado.
-- ============================================================

CREATE TRIGGER TR_VerificarPresupuestoProduccion_BI
BEFORE INSERT ON gastos_produccion
FOR EACH ROW
BEGIN
    DECLARE v_presupuesto DECIMAL(12,2);
    DECLARE v_gastado DECIMAL(12,2);

    SELECT presupuesto_asignado
      INTO v_presupuesto
    FROM produccion
    WHERE cod_produccion = NEW.cod_produccion;

    SELECT COALESCE(SUM(monto), 0)
      INTO v_gastado
    FROM gastos_produccion
    WHERE cod_produccion = NEW.cod_produccion;

    IF v_gastado + NEW.monto > v_presupuesto THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Operacion cancelada: el gasto supera el presupuesto de la produccion.';
    END IF;
END$$

CREATE TRIGGER TR_VerificarPresupuestoProduccion_BU
BEFORE UPDATE ON gastos_produccion
FOR EACH ROW
BEGIN
    DECLARE v_presupuesto DECIMAL(12,2);
    DECLARE v_gastado DECIMAL(12,2);

    SELECT presupuesto_asignado
      INTO v_presupuesto
    FROM produccion
    WHERE cod_produccion = NEW.cod_produccion;

    SELECT COALESCE(SUM(monto), 0)
      INTO v_gastado
    FROM gastos_produccion
    WHERE cod_produccion = NEW.cod_produccion
      AND id_gasto <> OLD.id_gasto;

    IF v_gastado + NEW.monto > v_presupuesto THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Operacion cancelada: la actualizacion supera el presupuesto de la produccion.';
    END IF;
END$$

-- ============================================================
-- TRIGGER 3: Registrar historial de uso de localizaciones
-- Registra cada plan de rodaje nuevo o cuando cambia su localización/fecha.
-- ============================================================

CREATE TRIGGER TR_RegistrarHistorialLocalizacion_AI
AFTER INSERT ON plan_rodaje
FOR EACH ROW
BEGIN
    INSERT INTO historial_localizacion
        (cod_localizacion, cod_produccion, cod_plan, fecha_uso, detalle)
    VALUES
        (NEW.cod_localizacion, NEW.cod_produccion, NEW.cod_plan, NEW.fecha,
         'Uso de localizacion registrado al crear el plan de rodaje');
END$$

CREATE TRIGGER TR_RegistrarHistorialLocalizacion_AU
AFTER UPDATE ON plan_rodaje
FOR EACH ROW
BEGIN
    IF OLD.cod_localizacion <> NEW.cod_localizacion
       OR OLD.fecha <> NEW.fecha THEN
        INSERT INTO historial_localizacion
            (cod_localizacion, cod_produccion, cod_plan, fecha_uso, detalle)
        VALUES
            (NEW.cod_localizacion, NEW.cod_produccion, NEW.cod_plan, NEW.fecha,
             'Cambio de localizacion o fecha en el plan de rodaje');
    END IF;
END$$

-- ============================================================
-- TRIGGER 4: Actualizar estado de producción según avance de escenas
-- Se activa al crear o modificar una escena.
-- ============================================================

CREATE TRIGGER TR_ActualizarEstadoProduccion_AI
AFTER INSERT ON escenas
FOR EACH ROW
BEGIN
    DECLARE v_total INT DEFAULT 0;
    DECLARE v_completadas INT DEFAULT 0;
    DECLARE v_en_proceso INT DEFAULT 0;

    SELECT COUNT(*),
           COALESCE(SUM(LOWER(estado) IN ('completada','completado','finalizada','finalizado')), 0),
           COALESCE(SUM(LOWER(estado) IN ('en proceso','en_proceso','rodaje')), 0)
      INTO v_total, v_completadas, v_en_proceso
    FROM escenas
    WHERE cod_produccion = NEW.cod_produccion;

    IF v_total > 0 AND v_completadas = v_total THEN
        UPDATE produccion
        SET etapa_actual = 'postproduccion',
            estado = 'En Proceso'
        WHERE cod_produccion = NEW.cod_produccion;
    ELSEIF v_en_proceso > 0 THEN
        UPDATE produccion
        SET etapa_actual = 'rodaje',
            estado = 'En Proceso'
        WHERE cod_produccion = NEW.cod_produccion;
    ELSE
        UPDATE produccion
        SET etapa_actual = 'preproduccion'
        WHERE cod_produccion = NEW.cod_produccion
          AND LOWER(COALESCE(estado,'')) <> 'finalizado';
    END IF;
END$$

CREATE TRIGGER TR_ActualizarEstadoProduccion_AU
AFTER UPDATE ON escenas
FOR EACH ROW
BEGIN
    DECLARE v_total INT DEFAULT 0;
    DECLARE v_completadas INT DEFAULT 0;
    DECLARE v_en_proceso INT DEFAULT 0;

    SELECT COUNT(*),
           COALESCE(SUM(LOWER(estado) IN ('completada','completado','finalizada','finalizado')), 0),
           COALESCE(SUM(LOWER(estado) IN ('en proceso','en_proceso','rodaje')), 0)
      INTO v_total, v_completadas, v_en_proceso
    FROM escenas
    WHERE cod_produccion = NEW.cod_produccion;

    IF v_total > 0 AND v_completadas = v_total THEN
        UPDATE produccion
        SET etapa_actual = 'postproduccion',
            estado = 'En Proceso'
        WHERE cod_produccion = NEW.cod_produccion;
    ELSEIF v_en_proceso > 0 THEN
        UPDATE produccion
        SET etapa_actual = 'rodaje',
            estado = 'En Proceso'
        WHERE cod_produccion = NEW.cod_produccion;
    ELSE
        UPDATE produccion
        SET etapa_actual = 'preproduccion'
        WHERE cod_produccion = NEW.cod_produccion
          AND LOWER(COALESCE(estado,'')) <> 'finalizado';
    END IF;
END$$

-- ============================================================
-- TRIGGER 5: Controlar cambios de versiones en postproducción
-- Guarda el valor anterior y el nuevo cuando cambia versiones_generadas.
-- ============================================================

CREATE TRIGGER TR_ControlarVersionesMaterial_AU
AFTER UPDATE ON postproduccion
FOR EACH ROW
BEGIN
    IF NOT (OLD.versiones_generadas <=> NEW.versiones_generadas) THEN
        INSERT INTO historial_versiones_material
            (cod_proceso, cod_produccion, version_anterior, version_nueva)
        VALUES
            (NEW.cod_proceso, NEW.cod_produccion,
             OLD.versiones_generadas, NEW.versiones_generadas);
    END IF;
END$$

-- ============================================================
-- FUNCION 1: Presupuesto estimado de una escena
-- Suma costo de la localización y recursos asignados al plan
-- que contiene el número de escena en escenas_programadas.
-- ============================================================

CREATE FUNCTION FN_CalcularPresupuestoEscena(p_id_escena INT)
RETURNS DECIMAL(12,2)
READS SQL DATA
BEGIN
    DECLARE v_presupuesto DECIMAL(12,2) DEFAULT 0.00;
    DECLARE v_localizacion DECIMAL(12,2) DEFAULT 0.00;
    DECLARE v_personal DECIMAL(12,2) DEFAULT 0.00;
    DECLARE v_equipo DECIMAL(12,2) DEFAULT 0.00;
    DECLARE v_num_escena VARCHAR(30);
    DECLARE v_localizacion_id INT;
    DECLARE v_produccion_id INT;

    SELECT num_escena, cod_localizacion, cod_produccion
      INTO v_num_escena, v_localizacion_id, v_produccion_id
    FROM escenas
    WHERE id_escena = p_id_escena;

    SELECT COALESCE(costo, 0)
      INTO v_localizacion
    FROM localizaciones
    WHERE cod_localizacion = v_localizacion_id;

    SELECT COALESCE(SUM(pe.tarifa_diaria), 0)
      INTO v_personal
    FROM plan_rodaje pr
    JOIN asignacion_personal ap ON ap.cod_plan = pr.cod_plan
    JOIN personal pe ON pe.cod_personal = ap.cod_personal
    WHERE pr.cod_produccion = v_produccion_id
      AND FIND_IN_SET(v_num_escena, REPLACE(pr.escenas_programadas, ' ', '')) > 0;

    SELECT COALESCE(SUM(ae.costo_diario), 0)
      INTO v_equipo
    FROM plan_rodaje pr
    JOIN asignacion_equipo ae ON ae.cod_plan = pr.cod_plan
    WHERE pr.cod_produccion = v_produccion_id
      AND FIND_IN_SET(v_num_escena, REPLACE(pr.escenas_programadas, ' ', '')) > 0;

    SET v_presupuesto = v_localizacion + v_personal + v_equipo;
    RETURN v_presupuesto;
END$$

-- ============================================================
-- FUNCION 2: Equipos disponibles en un intervalo de fechas
-- Devuelve la cantidad de equipos sin asignaciones que se crucen
-- con el periodo solicitado.
-- ============================================================

CREATE FUNCTION FN_ObtenerEquiposTecnicosDisponibles(
    p_fecha_inicio DATE,
    p_fecha_fin DATE
)
RETURNS INT
READS SQL DATA
BEGIN
    DECLARE v_cantidad INT DEFAULT 0;

    SELECT COUNT(*)
      INTO v_cantidad
    FROM equipo_tecnico et
    WHERE LOWER(COALESCE(et.estado,'')) NOT IN ('dañado','danado','fuera de servicio')
      AND NOT EXISTS (
          SELECT 1
          FROM asignacion_equipo ae
          WHERE ae.num_inventario = et.num_inventario
            AND ae.estado = 'asignado'
            AND ae.fecha_inicio <= p_fecha_fin
            AND ae.fecha_fin >= p_fecha_inicio
      );

    RETURN v_cantidad;
END$$

-- ============================================================
-- FUNCION 3: Estimar días restantes de postproducción
-- Si hay avance, extrapola usando el tiempo transcurrido.
-- Si aún no hay avance, utiliza el rango planificado.
-- ============================================================

CREATE FUNCTION FN_EstimarTiempoPostproduccion(p_cod_proceso INT)
RETURNS INT
READS SQL DATA
BEGIN
    DECLARE v_porcentaje DECIMAL(5,2) DEFAULT 0.00;
    DECLARE v_inicio DATE;
    DECLARE v_fin DATE;
    DECLARE v_transcurridos INT DEFAULT 0;
    DECLARE v_duracion_plan INT DEFAULT 0;
    DECLARE v_restantes INT DEFAULT 0;

    SELECT porcentaje_completado, fecha_inicio, fecha_fin_planificada
      INTO v_porcentaje, v_inicio, v_fin
    FROM postproduccion
    WHERE cod_proceso = p_cod_proceso;

    IF v_porcentaje >= 100 THEN
        RETURN 0;
    END IF;

    SET v_duracion_plan = GREATEST(COALESCE(DATEDIFF(v_fin, v_inicio), 0), 0);
    SET v_transcurridos = GREATEST(COALESCE(DATEDIFF(CURRENT_DATE, v_inicio), 0), 0);

    IF v_porcentaje > 0 AND v_transcurridos > 0 THEN
        SET v_restantes = CEIL(((100 - v_porcentaje) / v_porcentaje) * v_transcurridos);
    ELSE
        SET v_restantes = GREATEST(COALESCE(DATEDIFF(v_fin, CURRENT_DATE), v_duracion_plan), 0);
    END IF;

    RETURN v_restantes;
END$$

-- ============================================================
-- FUNCION 4: Costos diarios de recursos asignados a una producción
-- Suma tarifas del personal, costo diario de equipos y costo de
-- las localizaciones programadas para la fecha indicada.
-- ============================================================

CREATE FUNCTION FN_CalcularCostosDiarios(
    p_cod_produccion INT,
    p_fecha DATE
)
RETURNS DECIMAL(12,2)
READS SQL DATA
BEGIN
    DECLARE v_personal DECIMAL(12,2) DEFAULT 0.00;
    DECLARE v_equipo DECIMAL(12,2) DEFAULT 0.00;
    DECLARE v_localizaciones DECIMAL(12,2) DEFAULT 0.00;

    SELECT COALESCE(SUM(pe.tarifa_diaria), 0)
      INTO v_personal
    FROM plan_rodaje pr
    JOIN asignacion_personal ap ON ap.cod_plan = pr.cod_plan
    JOIN personal pe ON pe.cod_personal = ap.cod_personal
    WHERE pr.cod_produccion = p_cod_produccion
      AND p_fecha BETWEEN ap.fecha_inicio AND ap.fecha_fin
      AND ap.estado = 'asignado';

    SELECT COALESCE(SUM(ae.costo_diario), 0)
      INTO v_equipo
    FROM plan_rodaje pr
    JOIN asignacion_equipo ae ON ae.cod_plan = pr.cod_plan
    WHERE pr.cod_produccion = p_cod_produccion
      AND p_fecha BETWEEN ae.fecha_inicio AND ae.fecha_fin
      AND ae.estado = 'asignado';

    SELECT COALESCE(SUM(lo.costo), 0)
      INTO v_localizaciones
    FROM plan_rodaje pr
    JOIN localizaciones lo ON lo.cod_localizacion = pr.cod_localizacion
    WHERE pr.cod_produccion = p_cod_produccion
      AND pr.fecha = p_fecha;

    RETURN v_personal + v_equipo + v_localizaciones;
END$$

-- ============================================================
-- FUNCION 5: Verificar si se cuenta con el permiso requerido
-- Retorna 1 si el permiso coincide o no se necesita; de lo
-- contrario retorna 0.
-- ============================================================

CREATE FUNCTION FN_VerificarPermisosLocalizacion(
    p_cod_localizacion INT,
    p_permiso_obtenido VARCHAR(100)
)
RETURNS TINYINT
READS SQL DATA
BEGIN
    DECLARE v_permiso_requerido VARCHAR(100);

    SELECT permisos_necesarios
      INTO v_permiso_requerido
    FROM localizaciones
    WHERE cod_localizacion = p_cod_localizacion;

    IF v_permiso_requerido IS NULL
       OR TRIM(v_permiso_requerido) = ''
       OR LOWER(TRIM(v_permiso_requerido)) IN ('ninguno','no requiere','no') THEN
        RETURN 1;
    END IF;

    IF p_permiso_obtenido IS NOT NULL
       AND LOWER(TRIM(p_permiso_obtenido)) = LOWER(TRIM(v_permiso_requerido)) THEN
        RETURN 1;
    END IF;

    RETURN 0;
END$$

DELIMITER ;

-- ============================================================
-- C. CONSULTAS DE PRUEBA
-- Ejecuta estas consultas después de crear los objetos.
-- Los resultados dependen de los datos actuales de tu base.
-- ============================================================

-- Prueba función 1: presupuesto estimado de la escena con ID 1
SELECT FN_CalcularPresupuestoEscena(1) AS presupuesto_estimado_escena;

-- Prueba función 2: cantidad de equipos disponibles entre dos fechas
SELECT FN_ObtenerEquiposTecnicosDisponibles('2026-11-01', '2026-11-03')
       AS cantidad_equipos_disponibles;

-- Prueba función 3: días restantes estimados para un proceso de postproducción
SELECT FN_EstimarTiempoPostproduccion(1) AS dias_estimados_restantes;

-- Prueba función 4: costos de la producción 1 para una fecha concreta
SELECT FN_CalcularCostosDiarios(1, '2026-03-15') AS costos_diarios;

-- Prueba función 5: comparar el permiso recibido con el requerido
SELECT FN_VerificarPermisosLocalizacion(1, 'Permiso Municipal A')
       AS permiso_valido;

-- Consultar el historial de localizaciones y versiones
SELECT * FROM historial_localizacion ORDER BY id_historial DESC;
SELECT * FROM historial_versiones_material ORDER BY id_historial_version DESC;

-- Consultar asignaciones de recursos creadas para el taller
SELECT * FROM asignacion_equipo;
SELECT * FROM asignacion_personal;
SELECT * FROM gastos_produccion;

-- ============================================================
-- EJEMPLOS OPCIONALES PARA PROBAR TRIGGERS
-- No se ejecutan automáticamente: descomenta y adapta los IDs.
-- ============================================================

-- 1. Asignar un equipo a un plan. Usa fechas que no se crucen con
--    otras asignaciones del mismo equipo.
-- INSERT INTO asignacion_equipo
-- (num_inventario, cod_plan, fecha_inicio, fecha_fin, costo_diario, estado)
-- VALUES ('EQ-001', 1, '2026-11-01', '2026-11-02', 150.00, 'asignado');

-- 2. Registrar un gasto dentro del presupuesto de la producción.
-- INSERT INTO gastos_produccion
-- (cod_produccion, cod_plan, concepto, monto, fecha_gasto)
-- VALUES (1, 1, 'Transporte de equipo', 100.00, CURRENT_DATE);

-- 3. Cambiar el estado de una escena para probar actualización de producción.
-- UPDATE escenas SET estado = 'en proceso' WHERE id_escena = 1;

-- 4. Cambiar versiones_generadas para probar el historial de versiones.
-- UPDATE postproduccion
-- SET versiones_generadas = 'v2'
-- WHERE cod_proceso = 1;
