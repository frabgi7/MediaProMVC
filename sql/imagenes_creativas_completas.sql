-- --------------------------------------------------------
-- Host:                         127.0.0.1
-- Versión del servidor:         10.4.32-MariaDB - mariadb.org binary distribution
-- SO del servidor:              Win64
-- HeidiSQL Versión:             12.10.0.7000
-- --------------------------------------------------------

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET NAMES utf8 */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;


-- Volcando estructura de base de datos para imagenes_creativas
CREATE DATABASE IF NOT EXISTS `imagenes_creativas` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci */;
USE `imagenes_creativas`;

-- Volcando estructura para tabla imagenes_creativas.asignacion_equipo
CREATE TABLE IF NOT EXISTS `asignacion_equipo` (
  `id_asignacion` int(11) NOT NULL AUTO_INCREMENT,
  `num_inventario` varchar(30) NOT NULL,
  `cod_plan` int(11) NOT NULL,
  `fecha_inicio` date NOT NULL,
  `fecha_fin` date NOT NULL,
  `costo_diario` decimal(10,2) NOT NULL DEFAULT 0.00,
  `estado` varchar(20) NOT NULL DEFAULT 'asignado',
  PRIMARY KEY (`id_asignacion`),
  KEY `num_inventario` (`num_inventario`),
  KEY `cod_plan` (`cod_plan`),
  CONSTRAINT `asignacion_equipo_ibfk_1` FOREIGN KEY (`num_inventario`) REFERENCES `equipo_tecnico` (`num_inventario`),
  CONSTRAINT `asignacion_equipo_ibfk_2` FOREIGN KEY (`cod_plan`) REFERENCES `plan_rodaje` (`cod_plan`),
  CONSTRAINT `CONSTRAINT_1` CHECK (`fecha_fin` >= `fecha_inicio`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para tabla imagenes_creativas.asignacion_personal
CREATE TABLE IF NOT EXISTS `asignacion_personal` (
  `id_asignacion` int(11) NOT NULL AUTO_INCREMENT,
  `cod_personal` int(11) NOT NULL,
  `cod_plan` int(11) NOT NULL,
  `fecha_inicio` date NOT NULL,
  `fecha_fin` date NOT NULL,
  `estado` varchar(20) NOT NULL DEFAULT 'asignado',
  PRIMARY KEY (`id_asignacion`),
  KEY `cod_personal` (`cod_personal`),
  KEY `cod_plan` (`cod_plan`),
  CONSTRAINT `asignacion_personal_ibfk_1` FOREIGN KEY (`cod_personal`) REFERENCES `personal` (`cod_personal`),
  CONSTRAINT `asignacion_personal_ibfk_2` FOREIGN KEY (`cod_plan`) REFERENCES `plan_rodaje` (`cod_plan`),
  CONSTRAINT `CONSTRAINT_1` CHECK (`fecha_fin` >= `fecha_inicio`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para procedimiento imagenes_creativas.AsignarEquipoTecnico
DELIMITER //
CREATE PROCEDURE `AsignarEquipoTecnico`(
    IN p_cod_produccion INT,
    IN p_cod_plan INT,
    IN p_personal_tecnico_creativo TEXT,
    IN p_equipamiento TEXT
)
BEGIN

    -- Verificar que el plan exista y pertenezca a la producción
    IF NOT EXISTS (
        SELECT 1
        FROM plan_rodaje
        WHERE cod_plan = p_cod_plan
          AND cod_produccion = p_cod_produccion
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El plan de rodaje no existe o no pertenece a la producción indicada';
    END IF;

    -- Actualizar personal y equipo asignado
    UPDATE plan_rodaje
    SET
        equipo_tecnico_asignado = p_personal_tecnico_creativo,
        equipamiento_necesario = p_equipamiento
    WHERE cod_plan = p_cod_plan
      AND cod_produccion = p_cod_produccion;

    SELECT
        p_cod_produccion AS cod_produccion,
        p_cod_plan AS cod_plan,
        p_personal_tecnico_creativo AS personal_asignado,
        p_equipamiento AS equipamiento_asignado,
        'Equipo técnico y personal asignados correctamente' AS mensaje;

END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.CrearProduccionAudiovisual
DELIMITER //
CREATE PROCEDURE `CrearProduccionAudiovisual`(
    IN p_titulo VARCHAR(255),
    IN p_tipo VARCHAR(100),
    IN p_genero VARCHAR(100),
    IN p_cliente_financiador VARCHAR(255),
    IN p_director VARCHAR(255),
    IN p_productor_ejecutivo VARCHAR(255),
    IN p_presupuesto_asignado DECIMAL(12,2),
    IN p_fecha_inicio DATE,
    IN p_duracion_estimada INT
)
BEGIN

    IF p_titulo IS NULL OR TRIM(p_titulo) = '' THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El título de la producción es obligatorio';
    END IF;

    IF p_presupuesto_asignado IS NULL OR p_presupuesto_asignado <= 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El presupuesto debe ser mayor que cero';
    END IF;

    INSERT INTO produccion (
        titulo,
        tipo,
        genero,
        cliente_financiador,
        director,
        productor_ejecutivo,
        presupuesto_asignado,
        fecha_inicio,
        duracion_estimada,
        etapa_actual,
        estado
    )
    VALUES (
        p_titulo,
        p_tipo,
        p_genero,
        p_cliente_financiador,
        p_director,
        p_productor_ejecutivo,
        p_presupuesto_asignado,
        p_fecha_inicio,
        p_duracion_estimada,
        'Preproduccion',
        'En Proceso'
    );

    SELECT
        LAST_INSERT_ID() AS cod_produccion,
        p_titulo AS titulo,
        'Producción creada correctamente' AS mensaje;

END//
DELIMITER ;

-- Volcando estructura para tabla imagenes_creativas.distribucion_exhibicion
CREATE TABLE IF NOT EXISTS `distribucion_exhibicion` (
  `cod_distribucion` int(11) NOT NULL AUTO_INCREMENT,
  `cod_produccion` int(11) NOT NULL,
  `territorio` varchar(50) DEFAULT NULL,
  `plataforma` varchar(50) DEFAULT NULL,
  `distribuidor` varchar(100) DEFAULT NULL,
  `acuerdo_economico` varchar(100) DEFAULT NULL,
  `fechas` varchar(50) DEFAULT NULL,
  `mercados_objetivo` varchar(100) DEFAULT NULL,
  `materiales_promocionales` text DEFAULT NULL,
  `presupuesto_marketing` decimal(10,2) DEFAULT NULL,
  `resultados_obtenidos` text DEFAULT NULL,
  PRIMARY KEY (`cod_distribucion`),
  KEY `cod_produccion` (`cod_produccion`),
  CONSTRAINT `distribucion_exhibicion_ibfk_1` FOREIGN KEY (`cod_produccion`) REFERENCES `produccion` (`cod_produccion`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para tabla imagenes_creativas.equipo_tecnico
CREATE TABLE IF NOT EXISTS `equipo_tecnico` (
  `num_inventario` varchar(30) NOT NULL,
  `categoria` varchar(50) NOT NULL,
  `marca` varchar(50) DEFAULT NULL,
  `modelo` varchar(50) DEFAULT NULL,
  `caracteristicas_tecnicas` text DEFAULT NULL,
  `fecha_adquisicion` date DEFAULT NULL,
  `valor` decimal(10,2) DEFAULT NULL,
  `estado` varchar(30) DEFAULT NULL,
  `disponibilidad` varchar(30) DEFAULT NULL,
  `seguro` varchar(100) DEFAULT NULL,
  `mantenimientos_programados` date DEFAULT NULL,
  PRIMARY KEY (`num_inventario`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para tabla imagenes_creativas.escenas
CREATE TABLE IF NOT EXISTS `escenas` (
  `id_escena` int(11) NOT NULL AUTO_INCREMENT,
  `num_escena` int(11) NOT NULL,
  `cod_produccion` int(11) NOT NULL,
  `cod_localizacion` int(11) DEFAULT NULL,
  `guion_asociado` text DEFAULT NULL,
  `descripcion` text DEFAULT NULL,
  `personajes_involucrados` text DEFAULT NULL,
  `tiempo_estimado` time DEFAULT NULL,
  `complejidad_tecnica` varchar(50) DEFAULT NULL,
  `necesidades_especiales` text DEFAULT NULL,
  `estado` varchar(30) DEFAULT 'pendiente',
  PRIMARY KEY (`id_escena`),
  KEY `cod_produccion` (`cod_produccion`),
  KEY `cod_localizacion` (`cod_localizacion`),
  KEY `idx_escena_estado` (`estado`),
  CONSTRAINT `escenas_ibfk_1` FOREIGN KEY (`cod_produccion`) REFERENCES `produccion` (`cod_produccion`) ON DELETE CASCADE,
  CONSTRAINT `escenas_ibfk_2` FOREIGN KEY (`cod_localizacion`) REFERENCES `localizaciones` (`cod_localizacion`) ON DELETE SET NULL
) ENGINE=InnoDB AUTO_INCREMENT=12 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para función imagenes_creativas.FN_CalcularCostosDiarios
DELIMITER //
CREATE FUNCTION `FN_CalcularCostosDiarios`(p_cod_produccion INT,
    p_fecha DATE
) RETURNS decimal(12,2)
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
    JOIN localizaciones lo
      ON lo.cod_localizacion = pr.cod_localizacion
    WHERE pr.cod_produccion = p_cod_produccion
      AND pr.fecha = p_fecha;

    RETURN v_personal + v_equipo + v_localizaciones;
END//
DELIMITER ;

-- Volcando estructura para función imagenes_creativas.FN_CalcularPresupuestoEscena
DELIMITER //
CREATE FUNCTION `FN_CalcularPresupuestoEscena`(p_id_escena INT) RETURNS decimal(12,2)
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
      AND FIND_IN_SET(
          v_num_escena,
          REPLACE(pr.escenas_programadas, ' ', '')
      ) > 0;

    SELECT COALESCE(SUM(ae.costo_diario), 0)
    INTO v_equipo
    FROM plan_rodaje pr
    JOIN asignacion_equipo ae ON ae.cod_plan = pr.cod_plan
    WHERE pr.cod_produccion = v_produccion_id
      AND FIND_IN_SET(
          v_num_escena,
          REPLACE(pr.escenas_programadas, ' ', '')
      ) > 0;

    SET v_presupuesto =
        v_localizacion + v_personal + v_equipo;

    RETURN v_presupuesto;
END//
DELIMITER ;

-- Volcando estructura para función imagenes_creativas.FN_EstimarTiempoPostproduccion
DELIMITER //
CREATE FUNCTION `FN_EstimarTiempoPostproduccion`(p_cod_proceso INT
) RETURNS int(11)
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

    SET v_duracion_plan =
        GREATEST(COALESCE(DATEDIFF(v_fin, v_inicio), 0), 0);

    SET v_transcurridos =
        GREATEST(COALESCE(DATEDIFF(CURRENT_DATE, v_inicio), 0), 0);

    IF v_porcentaje > 0 AND v_transcurridos > 0 THEN

        SET v_restantes =
            CEIL(((100 - v_porcentaje) / v_porcentaje)
            * v_transcurridos);

    ELSE

        SET v_restantes =
            GREATEST(
                COALESCE(DATEDIFF(v_fin, CURRENT_DATE),
                         v_duracion_plan),
                0
            );

    END IF;

    RETURN v_restantes;
END//
DELIMITER ;

-- Volcando estructura para función imagenes_creativas.FN_ObtenerEquiposTecnicosDisponibles
DELIMITER //
CREATE FUNCTION `FN_ObtenerEquiposTecnicosDisponibles`(p_fecha_inicio DATE,
    p_fecha_fin DATE
) RETURNS int(11)
    READS SQL DATA
BEGIN
    DECLARE v_cantidad INT DEFAULT 0;

    SELECT COUNT(*)
    INTO v_cantidad
    FROM equipo_tecnico et
    WHERE LOWER(COALESCE(et.estado, ''))
          NOT IN ('dañado','danado','fuera de servicio')
      AND NOT EXISTS (
          SELECT 1
          FROM asignacion_equipo ae
          WHERE ae.num_inventario = et.num_inventario
            AND ae.estado = 'asignado'
            AND ae.fecha_inicio <= p_fecha_fin
            AND ae.fecha_fin >= p_fecha_inicio
      );

    RETURN v_cantidad;
END//
DELIMITER ;

-- Volcando estructura para función imagenes_creativas.FN_VerificarPermisosLocalizacion
DELIMITER //
CREATE FUNCTION `FN_VerificarPermisosLocalizacion`(p_cod_localizacion INT,
    p_permiso_obtenido VARCHAR(100)
) RETURNS tinyint(4)
    READS SQL DATA
BEGIN
    DECLARE v_permiso_requerido VARCHAR(100);

    SELECT permisos_necesarios
    INTO v_permiso_requerido
    FROM localizaciones
    WHERE cod_localizacion = p_cod_localizacion;

    IF v_permiso_requerido IS NULL
       OR TRIM(v_permiso_requerido) = ''
       OR LOWER(TRIM(v_permiso_requerido))
          IN ('ninguno','no requiere','no') THEN

        RETURN 1;

    END IF;

    IF p_permiso_obtenido IS NOT NULL
       AND LOWER(TRIM(p_permiso_obtenido))
           = LOWER(TRIM(v_permiso_requerido)) THEN

        RETURN 1;

    END IF;

    RETURN 0;
END//
DELIMITER ;

-- Volcando estructura para tabla imagenes_creativas.gastos_produccion
CREATE TABLE IF NOT EXISTS `gastos_produccion` (
  `id_gasto` int(11) NOT NULL AUTO_INCREMENT,
  `cod_produccion` int(11) NOT NULL,
  `cod_plan` int(11) DEFAULT NULL,
  `concepto` varchar(150) NOT NULL,
  `monto` decimal(12,2) NOT NULL,
  `fecha_gasto` date NOT NULL,
  `observaciones` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`id_gasto`),
  KEY `cod_produccion` (`cod_produccion`),
  KEY `cod_plan` (`cod_plan`),
  CONSTRAINT `gastos_produccion_ibfk_1` FOREIGN KEY (`cod_produccion`) REFERENCES `produccion` (`cod_produccion`),
  CONSTRAINT `gastos_produccion_ibfk_2` FOREIGN KEY (`cod_plan`) REFERENCES `plan_rodaje` (`cod_plan`),
  CONSTRAINT `CONSTRAINT_1` CHECK (`monto` >= 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para procedimiento imagenes_creativas.GestionarMaterialGrabado
DELIMITER //
CREATE PROCEDURE `GestionarMaterialGrabado`(
    IN p_cod_produccion INT,
    IN p_id_escena INT,
    IN p_cod_plan INT,
    IN p_toma INT,
    IN p_duracion TIME,
    IN p_formato VARCHAR(50),
    IN p_resolucion VARCHAR(50),
    IN p_camara_utilizada VARCHAR(100),
    IN p_tarjeta_disco VARCHAR(100),
    IN p_timecode_inicio VARCHAR(50),
    IN p_timecode_fin VARCHAR(50),
    IN p_audio_asociado VARCHAR(255),
    IN p_observaciones_director TEXT,
    IN p_calificacion VARCHAR(50)
)
BEGIN

    -- Verificar producción
    IF NOT EXISTS (
        SELECT 1
        FROM produccion
        WHERE cod_produccion = p_cod_produccion
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La producción indicada no existe';
    END IF;

    -- Verificar escena y producción
    IF NOT EXISTS (
        SELECT 1
        FROM escenas
        WHERE id_escena = p_id_escena
          AND cod_produccion = p_cod_produccion
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La escena no existe o no pertenece a la producción indicada';
    END IF;

    -- Verificar plan si fue suministrado
    IF p_cod_plan IS NOT NULL AND NOT EXISTS (
        SELECT 1
        FROM plan_rodaje
        WHERE cod_plan = p_cod_plan
          AND cod_produccion = p_cod_produccion
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El plan de rodaje no existe o no pertenece a la producción indicada';
    END IF;

    -- Registrar material grabado
    INSERT INTO material_grabado (
        cod_produccion,
        id_escena,
        cod_plan,
        toma,
        duracion,
        formato,
        resolucion,
        camara_utilizada,
        tarjeta_disco,
        timecode_inicio,
        timecode_fin,
        audio_asociado,
        observaciones_director,
        calificacion
    )
    VALUES (
        p_cod_produccion,
        p_id_escena,
        p_cod_plan,
        p_toma,
        p_duracion,
        p_formato,
        p_resolucion,
        p_camara_utilizada,
        p_tarjeta_disco,
        p_timecode_inicio,
        p_timecode_fin,
        p_audio_asociado,
        p_observaciones_director,
        COALESCE(p_calificacion, 'buena')
    );

    SELECT
        LAST_INSERT_ID() AS cod_material,
        p_cod_produccion AS cod_produccion,
        p_id_escena AS id_escena,
        'Material grabado registrado correctamente' AS mensaje;

END//
DELIMITER ;

-- Volcando estructura para tabla imagenes_creativas.historial_localizacion
CREATE TABLE IF NOT EXISTS `historial_localizacion` (
  `id_historial` int(11) NOT NULL AUTO_INCREMENT,
  `cod_localizacion` int(11) NOT NULL,
  `cod_produccion` int(11) NOT NULL,
  `cod_plan` int(11) NOT NULL,
  `fecha_uso` date NOT NULL,
  `fecha_registro` timestamp NOT NULL DEFAULT current_timestamp(),
  `detalle` varchar(255) NOT NULL,
  PRIMARY KEY (`id_historial`),
  KEY `cod_localizacion` (`cod_localizacion`),
  KEY `cod_produccion` (`cod_produccion`),
  KEY `cod_plan` (`cod_plan`),
  CONSTRAINT `historial_localizacion_ibfk_1` FOREIGN KEY (`cod_localizacion`) REFERENCES `localizaciones` (`cod_localizacion`),
  CONSTRAINT `historial_localizacion_ibfk_2` FOREIGN KEY (`cod_produccion`) REFERENCES `produccion` (`cod_produccion`),
  CONSTRAINT `historial_localizacion_ibfk_3` FOREIGN KEY (`cod_plan`) REFERENCES `plan_rodaje` (`cod_plan`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para tabla imagenes_creativas.historial_versiones_material
CREATE TABLE IF NOT EXISTS `historial_versiones_material` (
  `id_historial_version` int(11) NOT NULL AUTO_INCREMENT,
  `cod_proceso` int(11) NOT NULL,
  `cod_produccion` int(11) NOT NULL,
  `version_anterior` varchar(100) DEFAULT NULL,
  `version_nueva` varchar(100) DEFAULT NULL,
  `fecha_cambio` timestamp NOT NULL DEFAULT current_timestamp(),
  PRIMARY KEY (`id_historial_version`),
  KEY `cod_proceso` (`cod_proceso`),
  KEY `cod_produccion` (`cod_produccion`),
  CONSTRAINT `historial_versiones_material_ibfk_1` FOREIGN KEY (`cod_proceso`) REFERENCES `postproduccion` (`cod_proceso`),
  CONSTRAINT `historial_versiones_material_ibfk_2` FOREIGN KEY (`cod_produccion`) REFERENCES `produccion` (`cod_produccion`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para tabla imagenes_creativas.localizaciones
CREATE TABLE IF NOT EXISTS `localizaciones` (
  `cod_localizacion` int(11) NOT NULL AUTO_INCREMENT,
  `nombre` varchar(100) NOT NULL,
  `direccion` varchar(150) DEFAULT NULL,
  `coordenadas` varchar(50) DEFAULT NULL,
  `tipo` varchar(30) DEFAULT NULL,
  `propietario` varchar(100) DEFAULT NULL,
  `caracteristicas` text DEFAULT NULL,
  `permisos_necesarios` varchar(100) DEFAULT NULL,
  `costo` decimal(10,2) DEFAULT NULL,
  `limitaciones_uso` text DEFAULT NULL,
  `facilidades` text DEFAULT NULL,
  `accesibilidad` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`cod_localizacion`)
) ENGINE=InnoDB AUTO_INCREMENT=12 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para tabla imagenes_creativas.material_grabado
CREATE TABLE IF NOT EXISTS `material_grabado` (
  `cod_material` int(11) NOT NULL AUTO_INCREMENT,
  `cod_produccion` int(11) NOT NULL,
  `id_escena` int(11) NOT NULL,
  `cod_plan` int(11) DEFAULT NULL,
  `toma` int(11) NOT NULL,
  `duracion` time DEFAULT NULL,
  `formato` varchar(30) DEFAULT NULL,
  `resolucion` varchar(30) DEFAULT NULL,
  `camara_utilizada` varchar(50) DEFAULT NULL,
  `tarjeta_disco` varchar(50) DEFAULT NULL,
  `timecode_inicio` varchar(20) DEFAULT NULL,
  `timecode_fin` varchar(20) DEFAULT NULL,
  `audio_asociado` varchar(100) DEFAULT NULL,
  `observaciones_director` text DEFAULT NULL,
  `calificacion` varchar(20) DEFAULT 'buena',
  PRIMARY KEY (`cod_material`),
  KEY `cod_produccion` (`cod_produccion`),
  KEY `cod_plan` (`cod_plan`),
  KEY `idx_material_escena_toma` (`id_escena`,`toma`),
  CONSTRAINT `material_grabado_ibfk_1` FOREIGN KEY (`id_escena`) REFERENCES `escenas` (`id_escena`) ON DELETE CASCADE,
  CONSTRAINT `material_grabado_ibfk_2` FOREIGN KEY (`cod_produccion`) REFERENCES `produccion` (`cod_produccion`) ON DELETE CASCADE,
  CONSTRAINT `material_grabado_ibfk_3` FOREIGN KEY (`cod_plan`) REFERENCES `plan_rodaje` (`cod_plan`) ON DELETE SET NULL
) ENGINE=InnoDB AUTO_INCREMENT=12 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para tabla imagenes_creativas.personal
CREATE TABLE IF NOT EXISTS `personal` (
  `cod_personal` int(11) NOT NULL AUTO_INCREMENT,
  `nombres` varchar(100) NOT NULL,
  `apellidos` varchar(100) NOT NULL,
  `especialidad` varchar(50) DEFAULT NULL,
  `experiencia_previa` varchar(100) DEFAULT NULL,
  `portfolio` text DEFAULT NULL,
  `disponibilidad` varchar(30) DEFAULT NULL,
  `tarifa_diaria` decimal(10,2) DEFAULT NULL,
  `contacto` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`cod_personal`)
) ENGINE=InnoDB AUTO_INCREMENT=12 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para procedimiento imagenes_creativas.PlanificarRodaje
DELIMITER //
CREATE PROCEDURE `PlanificarRodaje`(
    IN p_cod_produccion INT,
    IN p_cod_localizacion INT,
    IN p_dia_rodaje INT,
    IN p_fecha DATE,
    IN p_horario_inicio TIME,
    IN p_horario_fin TIME,
    IN p_escenas_programadas VARCHAR(100),
    IN p_personajes_requeridos TEXT,
    IN p_equipo_tecnico_asignado TEXT,
    IN p_equipamiento_necesario TEXT,
    IN p_requerimientos_especiales TEXT,
    IN p_plan_contingencia TEXT
)
BEGIN

    -- Verificar producción
    IF NOT EXISTS (
        SELECT 1
        FROM produccion
        WHERE cod_produccion = p_cod_produccion
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La producción indicada no existe';
    END IF;

    -- Verificar localización
    IF NOT EXISTS (
        SELECT 1
        FROM localizaciones
        WHERE cod_localizacion = p_cod_localizacion
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La localización indicada no existe';
    END IF;

    -- Validar día de rodaje
    IF p_dia_rodaje IS NULL OR p_dia_rodaje <= 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El día de rodaje debe ser mayor que cero';
    END IF;

    -- Crear planificación
    INSERT INTO plan_rodaje (
        cod_produccion,
        cod_localizacion,
        dia_rodaje,
        fecha,
        horario_inicio,
        horario_fin,
        escenas_programadas,
        personajes_requeridos,
        equipo_tecnico_asignado,
        equipamiento_necesario,
        requerimientos_especiales,
        plan_contingencia
    )
    VALUES (
        p_cod_produccion,
        p_cod_localizacion,
        p_dia_rodaje,
        p_fecha,
        p_horario_inicio,
        p_horario_fin,
        p_escenas_programadas,
        p_personajes_requeridos,
        p_equipo_tecnico_asignado,
        p_equipamiento_necesario,
        p_requerimientos_especiales,
        p_plan_contingencia
    );

    SELECT
        LAST_INSERT_ID() AS cod_plan,
        p_cod_produccion AS cod_produccion,
        p_fecha AS fecha,
        'Plan de rodaje creado correctamente' AS mensaje;

END//
DELIMITER ;

-- Volcando estructura para tabla imagenes_creativas.plan_rodaje
CREATE TABLE IF NOT EXISTS `plan_rodaje` (
  `cod_plan` int(11) NOT NULL AUTO_INCREMENT,
  `cod_produccion` int(11) NOT NULL,
  `cod_localizacion` int(11) NOT NULL,
  `dia_rodaje` int(11) NOT NULL,
  `fecha` date NOT NULL,
  `horario_inicio` time DEFAULT NULL,
  `horario_fin` time DEFAULT NULL,
  `escenas_programadas` varchar(100) DEFAULT NULL,
  `personajes_requeridos` text DEFAULT NULL,
  `equipo_tecnico_asignado` text DEFAULT NULL,
  `equipamiento_necesario` text DEFAULT NULL,
  `requerimientos_especiales` text DEFAULT NULL,
  `plan_contingencia` text DEFAULT NULL,
  PRIMARY KEY (`cod_plan`),
  KEY `cod_produccion` (`cod_produccion`),
  KEY `cod_localizacion` (`cod_localizacion`),
  CONSTRAINT `plan_rodaje_ibfk_1` FOREIGN KEY (`cod_produccion`) REFERENCES `produccion` (`cod_produccion`) ON DELETE CASCADE,
  CONSTRAINT `plan_rodaje_ibfk_2` FOREIGN KEY (`cod_localizacion`) REFERENCES `localizaciones` (`cod_localizacion`)
) ENGINE=InnoDB AUTO_INCREMENT=13 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para tabla imagenes_creativas.postproduccion
CREATE TABLE IF NOT EXISTS `postproduccion` (
  `cod_proceso` int(11) NOT NULL AUTO_INCREMENT,
  `cod_produccion` int(11) NOT NULL,
  `tipo_proceso` varchar(50) NOT NULL,
  `responsable` varchar(100) DEFAULT NULL,
  `fecha_inicio` date DEFAULT NULL,
  `fecha_fin_planificada` date DEFAULT NULL,
  `porcentaje_completado` decimal(5,2) DEFAULT 0.00,
  `material_utilizado` text DEFAULT NULL,
  `software` varchar(100) DEFAULT NULL,
  `versiones_generadas` varchar(100) DEFAULT NULL,
  `aprobaciones_necesarias` text DEFAULT NULL,
  `estado` varchar(30) DEFAULT NULL,
  PRIMARY KEY (`cod_proceso`),
  KEY `cod_produccion` (`cod_produccion`),
  CONSTRAINT `postproduccion_ibfk_1` FOREIGN KEY (`cod_produccion`) REFERENCES `produccion` (`cod_produccion`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=12 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para tabla imagenes_creativas.produccion
CREATE TABLE IF NOT EXISTS `produccion` (
  `cod_produccion` int(11) NOT NULL AUTO_INCREMENT,
  `titulo` varchar(150) NOT NULL,
  `tipo` varchar(50) NOT NULL,
  `genero` varchar(50) DEFAULT NULL,
  `cliente_financiador` varchar(100) DEFAULT NULL,
  `director` varchar(100) DEFAULT NULL,
  `productor_ejecutivo` varchar(100) DEFAULT NULL,
  `presupuesto_asignado` decimal(12,2) NOT NULL,
  `fecha_inicio` date DEFAULT NULL,
  `duracion_estimada` varchar(50) DEFAULT NULL,
  `etapa_actual` varchar(50) DEFAULT NULL,
  `estado` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`cod_produccion`),
  KEY `idx_produccion_etapa` (`etapa_actual`),
  KEY `idx_prod_tipo_etapa` (`tipo`,`etapa_actual`)
) ENGINE=InnoDB AUTO_INCREMENT=13 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para procedimiento imagenes_creativas.ProgramarProcesoPostproduccion
DELIMITER //
CREATE PROCEDURE `ProgramarProcesoPostproduccion`(
    IN p_cod_produccion INT,
    IN p_tipo_proceso VARCHAR(100),
    IN p_responsable VARCHAR(255),
    IN p_fecha_inicio DATE,
    IN p_fecha_fin_planificada DATE,
    IN p_porcentaje_completado DECIMAL(5,2),
    IN p_material_utilizado TEXT,
    IN p_software VARCHAR(255),
    IN p_versiones_generadas TEXT,
    IN p_aprobaciones_necesarias TEXT,
    IN p_estado VARCHAR(50)
)
BEGIN

    -- Verificar producción
    IF NOT EXISTS (
        SELECT 1
        FROM produccion
        WHERE cod_produccion = p_cod_produccion
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La producción indicada no existe';
    END IF;

    -- Validar porcentaje
    IF p_porcentaje_completado < 0
       OR p_porcentaje_completado > 100 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El porcentaje debe estar entre 0 y 100';
    END IF;

    -- Validar fechas
    IF p_fecha_fin_planificada IS NOT NULL
       AND p_fecha_inicio IS NOT NULL
       AND p_fecha_fin_planificada < p_fecha_inicio THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La fecha final no puede ser anterior a la fecha inicial';
    END IF;

    INSERT INTO postproduccion (
        cod_produccion,
        tipo_proceso,
        responsable,
        fecha_inicio,
        fecha_fin_planificada,
        porcentaje_completado,
        material_utilizado,
        software,
        versiones_generadas,
        aprobaciones_necesarias,
        estado
    )
    VALUES (
        p_cod_produccion,
        p_tipo_proceso,
        p_responsable,
        p_fecha_inicio,
        p_fecha_fin_planificada,
        COALESCE(p_porcentaje_completado, 0),
        p_material_utilizado,
        p_software,
        p_versiones_generadas,
        p_aprobaciones_necesarias,
        COALESCE(p_estado, 'En Proceso')
    );

    SELECT
        LAST_INSERT_ID() AS cod_proceso,
        p_cod_produccion AS cod_produccion,
        'Proceso de postproducción programado correctamente' AS mensaje;

END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_ActualizarEquipo
DELIMITER //
CREATE PROCEDURE `sp_ActualizarEquipo`(
    IN p_num_inventario VARCHAR(30),
    IN p_categoria VARCHAR(50),
    IN p_marca VARCHAR(50),
    IN p_modelo VARCHAR(50),
    IN p_caracteristicas_tecnicas TEXT,
    IN p_fecha_adquisicion DATE,
    IN p_valor DECIMAL(10,2),
    IN p_estado VARCHAR(30),
    IN p_disponibilidad VARCHAR(30),
    IN p_seguro VARCHAR(100),
    IN p_mantenimientos_programados DATE
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    IF NOT EXISTS (
        SELECT 1 FROM equipo_tecnico
        WHERE num_inventario = p_num_inventario
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El equipo no existe';
    END IF;

    IF p_categoria IS NULL OR TRIM(p_categoria) = '' THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La categoria es obligatoria';
    END IF;

    IF p_valor IS NOT NULL AND p_valor < 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El valor no puede ser negativo';
    END IF;

    UPDATE equipo_tecnico
    SET categoria = p_categoria,
        marca = p_marca,
        modelo = p_modelo,
        caracteristicas_tecnicas = p_caracteristicas_tecnicas,
        fecha_adquisicion = p_fecha_adquisicion,
        valor = p_valor,
        estado = p_estado,
        disponibilidad = p_disponibilidad,
        seguro = p_seguro,
        mantenimientos_programados = p_mantenimientos_programados
    WHERE num_inventario = p_num_inventario;

    COMMIT;

    SELECT 'Equipo actualizado correctamente' AS resultado;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_ActualizarEscena
DELIMITER //
CREATE PROCEDURE `sp_ActualizarEscena`(
    IN p_id_escena INT,
    IN p_num_escena INT,
    IN p_cod_produccion INT,
    IN p_cod_localizacion INT,
    IN p_guion_asociado TEXT,
    IN p_descripcion TEXT,
    IN p_personajes_involucrados TEXT,
    IN p_tiempo_estimado TIME,
    IN p_complejidad_tecnica VARCHAR(50),
    IN p_necesidades_especiales TEXT,
    IN p_estado VARCHAR(30)
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    IF NOT EXISTS (
        SELECT 1 FROM escenas
        WHERE id_escena = p_id_escena
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La escena indicada no existe';
    END IF;

    IF NOT EXISTS (
        SELECT 1 FROM produccion
        WHERE cod_produccion = p_cod_produccion
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La produccion indicada no existe';
    END IF;

    IF p_cod_localizacion IS NOT NULL AND NOT EXISTS (
        SELECT 1 FROM localizaciones
        WHERE cod_localizacion = p_cod_localizacion
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La localizacion indicada no existe';
    END IF;

    UPDATE escenas
    SET num_escena = p_num_escena,
        cod_produccion = p_cod_produccion,
        cod_localizacion = p_cod_localizacion,
        guion_asociado = p_guion_asociado,
        descripcion = p_descripcion,
        personajes_involucrados = p_personajes_involucrados,
        tiempo_estimado = p_tiempo_estimado,
        complejidad_tecnica = p_complejidad_tecnica,
        necesidades_especiales = p_necesidades_especiales,
        estado = p_estado
    WHERE id_escena = p_id_escena;

    COMMIT;

    SELECT 'Escena actualizada correctamente' AS mensaje;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_ActualizarLocalizacion
DELIMITER //
CREATE PROCEDURE `sp_ActualizarLocalizacion`(
    IN p_cod_localizacion INT,
    IN p_nombre VARCHAR(100),
    IN p_direccion VARCHAR(150),
    IN p_coordenadas VARCHAR(50),
    IN p_tipo VARCHAR(30),
    IN p_propietario VARCHAR(100),
    IN p_caracteristicas TEXT,
    IN p_permisos_necesarios VARCHAR(100),
    IN p_costo DECIMAL(10,2),
    IN p_limitaciones_uso TEXT,
    IN p_facilidades TEXT,
    IN p_accesibilidad VARCHAR(20)
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    IF NOT EXISTS (
        SELECT 1 FROM localizaciones
        WHERE cod_localizacion = p_cod_localizacion
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La localizacion no existe';
    END IF;

    IF p_nombre IS NULL OR TRIM(p_nombre) = '' THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El nombre de la localizacion es obligatorio';
    END IF;

    IF p_costo IS NOT NULL AND p_costo < 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El costo no puede ser negativo';
    END IF;

    UPDATE localizaciones
    SET
        nombre = p_nombre,
        direccion = p_direccion,
        coordenadas = p_coordenadas,
        tipo = p_tipo,
        propietario = p_propietario,
        caracteristicas = p_caracteristicas,
        permisos_necesarios = p_permisos_necesarios,
        costo = p_costo,
        limitaciones_uso = p_limitaciones_uso,
        facilidades = p_facilidades,
        accesibilidad = p_accesibilidad
    WHERE cod_localizacion = p_cod_localizacion;

    COMMIT;

    SELECT 'Localizacion actualizada correctamente' AS resultado;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_ActualizarPersonal
DELIMITER //
CREATE PROCEDURE `sp_ActualizarPersonal`(
    IN p_cod_personal INT,
    IN p_nombres VARCHAR(100),
    IN p_apellidos VARCHAR(100),
    IN p_especialidad VARCHAR(50),
    IN p_experiencia_previa VARCHAR(100),
    IN p_portfolio TEXT,
    IN p_disponibilidad VARCHAR(30),
    IN p_tarifa_diaria DECIMAL(10,2),
    IN p_contacto VARCHAR(100)
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    IF NOT EXISTS (
        SELECT 1 FROM personal
        WHERE cod_personal = p_cod_personal
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El registro de personal no existe';
    END IF;

    IF p_nombres IS NULL OR TRIM(p_nombres) = ''
       OR p_apellidos IS NULL OR TRIM(p_apellidos) = '' THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Nombres y apellidos son obligatorios';
    END IF;

    IF p_tarifa_diaria IS NOT NULL AND p_tarifa_diaria < 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La tarifa no puede ser negativa';
    END IF;

    UPDATE personal
    SET nombres = p_nombres,
        apellidos = p_apellidos,
        especialidad = p_especialidad,
        experiencia_previa = p_experiencia_previa,
        portfolio = p_portfolio,
        disponibilidad = p_disponibilidad,
        tarifa_diaria = p_tarifa_diaria,
        contacto = p_contacto
    WHERE cod_personal = p_cod_personal;

    COMMIT;

    SELECT 'Personal actualizado correctamente' AS resultado;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_ActualizarPlanRodaje
DELIMITER //
CREATE PROCEDURE `sp_ActualizarPlanRodaje`(
    IN p_cod_plan INT,
    IN p_cod_produccion INT,
    IN p_cod_localizacion INT,
    IN p_dia_rodaje INT,
    IN p_fecha DATE,
    IN p_horario_inicio TIME,
    IN p_horario_fin TIME,
    IN p_escenas_programadas VARCHAR(100),
    IN p_personajes_requeridos TEXT,
    IN p_equipo_tecnico_asignado TEXT,
    IN p_equipamiento_necesario TEXT,
    IN p_requerimientos_especiales TEXT,
    IN p_plan_contingencia TEXT
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    IF NOT EXISTS (
        SELECT 1 FROM plan_rodaje
        WHERE cod_plan = p_cod_plan
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El plan de rodaje indicado no existe';
    END IF;

    IF NOT EXISTS (
        SELECT 1 FROM produccion
        WHERE cod_produccion = p_cod_produccion
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La produccion indicada no existe';
    END IF;

    IF NOT EXISTS (
        SELECT 1 FROM localizaciones
        WHERE cod_localizacion = p_cod_localizacion
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La localizacion indicada no existe';
    END IF;

    UPDATE plan_rodaje
    SET cod_produccion = p_cod_produccion,
        cod_localizacion = p_cod_localizacion,
        dia_rodaje = p_dia_rodaje,
        fecha = p_fecha,
        horario_inicio = p_horario_inicio,
        horario_fin = p_horario_fin,
        escenas_programadas = p_escenas_programadas,
        personajes_requeridos = p_personajes_requeridos,
        equipo_tecnico_asignado = p_equipo_tecnico_asignado,
        equipamiento_necesario = p_equipamiento_necesario,
        requerimientos_especiales = p_requerimientos_especiales,
        plan_contingencia = p_plan_contingencia
    WHERE cod_plan = p_cod_plan;

    COMMIT;

    SELECT 'Plan de rodaje actualizado correctamente' AS mensaje;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_ActualizarProduccion
DELIMITER //
CREATE PROCEDURE `sp_ActualizarProduccion`(
    IN p_id INT,
    IN p_titulo VARCHAR(150),
    IN p_tipo VARCHAR(50),
    IN p_genero VARCHAR(50),
    IN p_cliente VARCHAR(100),
    IN p_director VARCHAR(100),
    IN p_productor VARCHAR(100),
    IN p_presupuesto DECIMAL(12,2),
    IN p_fecha DATE,
    IN p_duracion VARCHAR(50),
    IN p_etapa VARCHAR(50),
    IN p_estado VARCHAR(50)
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    IF NOT EXISTS (
        SELECT 1 FROM produccion
        WHERE cod_produccion = p_id
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La produccion no existe';
    END IF;

    IF p_titulo IS NULL OR TRIM(p_titulo) = ''
       OR p_tipo IS NULL OR TRIM(p_tipo) = ''
       OR p_presupuesto IS NULL OR p_presupuesto <= 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Datos obligatorios invalidos';
    END IF;

    UPDATE produccion
    SET titulo = p_titulo,
        tipo = p_tipo,
        genero = p_genero,
        cliente_financiador = p_cliente,
        director = p_director,
        productor_ejecutivo = p_productor,
        presupuesto_asignado = p_presupuesto,
        fecha_inicio = p_fecha,
        duracion_estimada = p_duracion,
        etapa_actual = p_etapa,
        estado = p_estado
    WHERE cod_produccion = p_id;

    COMMIT;

    SELECT 'Produccion actualizada correctamente' AS mensaje;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_ActualizarTalento
DELIMITER //
CREATE PROCEDURE `sp_ActualizarTalento`(
    IN p_cod_talento INT,
    IN p_nombres VARCHAR(100),
    IN p_apellidos VARCHAR(100),
    IN p_doc_identidad VARCHAR(20),
    IN p_fecha_nacimiento DATE,
    IN p_representante VARCHAR(100),
    IN p_caracteristicas_fisicas TEXT,
    IN p_habilidades_especiales TEXT,
    IN p_trabajos_previos TEXT,
    IN p_disponibilidad VARCHAR(30),
    IN p_categoria_sindical VARCHAR(50),
    IN p_cache DECIMAL(10,2),
    IN p_ruta_fotografia VARCHAR(255)
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    IF NOT EXISTS (
        SELECT 1 FROM talento
        WHERE cod_talento = p_cod_talento
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El talento indicado no existe';
    END IF;

    IF EXISTS (
        SELECT 1 FROM talento
        WHERE doc_identidad = p_doc_identidad
        AND cod_talento <> p_cod_talento
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El documento ya pertenece a otro talento';
    END IF;

    UPDATE talento
    SET nombres = p_nombres,
        apellidos = p_apellidos,
        doc_identidad = p_doc_identidad,
        fecha_nacimiento = p_fecha_nacimiento,
        representante = p_representante,
        caracteristicas_fisicas = p_caracteristicas_fisicas,
        habilidades_especiales = p_habilidades_especiales,
        trabajos_previos = p_trabajos_previos,
        disponibilidad = p_disponibilidad,
        categoria_sindical = p_categoria_sindical,
        cache = p_cache,
        ruta_fotografia = p_ruta_fotografia
    WHERE cod_talento = p_cod_talento;

    COMMIT;
    SELECT 'Talento actualizado correctamente' AS mensaje;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_BuscarEquipos
DELIMITER //
CREATE PROCEDURE `sp_BuscarEquipos`(
    IN p_texto VARCHAR(150)
)
BEGIN
    SELECT *
    FROM equipo_tecnico
    WHERE num_inventario LIKE CONCAT('%', p_texto, '%')
       OR categoria LIKE CONCAT('%', p_texto, '%')
       OR marca LIKE CONCAT('%', p_texto, '%')
       OR modelo LIKE CONCAT('%', p_texto, '%')
       OR estado LIKE CONCAT('%', p_texto, '%')
       OR disponibilidad LIKE CONCAT('%', p_texto, '%')
    ORDER BY num_inventario;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_BuscarEscenas
DELIMITER //
CREATE PROCEDURE `sp_BuscarEscenas`(
    IN p_texto VARCHAR(150)
)
BEGIN
    SELECT *
    FROM escenas
    WHERE descripcion LIKE CONCAT('%', p_texto, '%')
       OR guion_asociado LIKE CONCAT('%', p_texto, '%')
       OR personajes_involucrados LIKE CONCAT('%', p_texto, '%')
       OR estado LIKE CONCAT('%', p_texto, '%')
       OR CAST(num_escena AS CHAR) LIKE CONCAT('%', p_texto, '%')
    ORDER BY id_escena;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_BuscarLocalizaciones
DELIMITER //
CREATE PROCEDURE `sp_BuscarLocalizaciones`(
    IN p_texto VARCHAR(150)
)
BEGIN
    SELECT *
    FROM localizaciones
    WHERE
        nombre LIKE CONCAT('%', p_texto, '%')
        OR direccion LIKE CONCAT('%', p_texto, '%')
        OR tipo LIKE CONCAT('%', p_texto, '%')
        OR propietario LIKE CONCAT('%', p_texto, '%')
        OR caracteristicas LIKE CONCAT('%', p_texto, '%')
        OR accesibilidad LIKE CONCAT('%', p_texto, '%')
    ORDER BY cod_localizacion;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_BuscarPersonal
DELIMITER //
CREATE PROCEDURE `sp_BuscarPersonal`(
    IN p_texto VARCHAR(150)
)
BEGIN
    SELECT *
    FROM personal
    WHERE nombres LIKE CONCAT('%', p_texto, '%')
       OR apellidos LIKE CONCAT('%', p_texto, '%')
       OR especialidad LIKE CONCAT('%', p_texto, '%')
       OR experiencia_previa LIKE CONCAT('%', p_texto, '%')
       OR disponibilidad LIKE CONCAT('%', p_texto, '%')
       OR contacto LIKE CONCAT('%', p_texto, '%')
    ORDER BY cod_personal;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_BuscarPlanesRodaje
DELIMITER //
CREATE PROCEDURE `sp_BuscarPlanesRodaje`(
    IN p_texto VARCHAR(150)
)
BEGIN
    SELECT *
    FROM plan_rodaje
    WHERE escenas_programadas LIKE CONCAT('%', p_texto, '%')
       OR personajes_requeridos LIKE CONCAT('%', p_texto, '%')
       OR equipo_tecnico_asignado LIKE CONCAT('%', p_texto, '%')
       OR equipamiento_necesario LIKE CONCAT('%', p_texto, '%')
       OR requerimientos_especiales LIKE CONCAT('%', p_texto, '%')
       OR plan_contingencia LIKE CONCAT('%', p_texto, '%')
       OR CAST(cod_produccion AS CHAR) LIKE CONCAT('%', p_texto, '%')
       OR CAST(cod_localizacion AS CHAR) LIKE CONCAT('%', p_texto, '%')
    ORDER BY cod_plan;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_BuscarProducciones
DELIMITER //
CREATE PROCEDURE `sp_BuscarProducciones`(
    IN p_texto VARCHAR(150)
)
BEGIN
    SELECT *
    FROM produccion
    WHERE titulo LIKE CONCAT('%', p_texto, '%')
       OR tipo LIKE CONCAT('%', p_texto, '%')
       OR genero LIKE CONCAT('%', p_texto, '%')
       OR director LIKE CONCAT('%', p_texto, '%')
       OR cliente_financiador LIKE CONCAT('%', p_texto, '%')
    ORDER BY cod_produccion;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_BuscarTalentos
DELIMITER //
CREATE PROCEDURE `sp_BuscarTalentos`(
    IN p_texto VARCHAR(100)
)
BEGIN
    SELECT *
    FROM talento
    WHERE nombres LIKE CONCAT('%', p_texto, '%')
       OR apellidos LIKE CONCAT('%', p_texto, '%')
       OR doc_identidad LIKE CONCAT('%', p_texto, '%')
       OR representante LIKE CONCAT('%', p_texto, '%')
    ORDER BY cod_talento;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_EliminarEquipo
DELIMITER //
CREATE PROCEDURE `sp_EliminarEquipo`(
    IN p_num_inventario VARCHAR(30)
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    IF NOT EXISTS (
        SELECT 1 FROM equipo_tecnico
        WHERE num_inventario = p_num_inventario
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El equipo no existe';
    END IF;

    DELETE FROM equipo_tecnico
    WHERE num_inventario = p_num_inventario;

    COMMIT;

    SELECT 'Equipo eliminado correctamente' AS resultado;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_EliminarEscena
DELIMITER //
CREATE PROCEDURE `sp_EliminarEscena`(
    IN p_id_escena INT
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    IF NOT EXISTS (
        SELECT 1 FROM escenas
        WHERE id_escena = p_id_escena
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La escena indicada no existe';
    END IF;

    DELETE FROM escenas
    WHERE id_escena = p_id_escena;

    COMMIT;

    SELECT 'Escena eliminada correctamente' AS mensaje;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_EliminarLocalizacion
DELIMITER //
CREATE PROCEDURE `sp_EliminarLocalizacion`(
    IN p_cod_localizacion INT
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    IF NOT EXISTS (
        SELECT 1 FROM localizaciones
        WHERE cod_localizacion = p_cod_localizacion
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La localizacion no existe';
    END IF;

    DELETE FROM localizaciones
    WHERE cod_localizacion = p_cod_localizacion;

    COMMIT;

    SELECT 'Localizacion eliminada correctamente' AS resultado;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_EliminarPersonal
DELIMITER //
CREATE PROCEDURE `sp_EliminarPersonal`(
    IN p_cod_personal INT
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    IF NOT EXISTS (
        SELECT 1 FROM personal
        WHERE cod_personal = p_cod_personal
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El registro de personal no existe';
    END IF;

    DELETE FROM personal
    WHERE cod_personal = p_cod_personal;

    COMMIT;

    SELECT 'Personal eliminado correctamente' AS resultado;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_EliminarPlanRodaje
DELIMITER //
CREATE PROCEDURE `sp_EliminarPlanRodaje`(
    IN p_cod_plan INT
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    IF NOT EXISTS (
        SELECT 1 FROM plan_rodaje
        WHERE cod_plan = p_cod_plan
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El plan de rodaje indicado no existe';
    END IF;

    DELETE FROM plan_rodaje
    WHERE cod_plan = p_cod_plan;

    COMMIT;

    SELECT 'Plan de rodaje eliminado correctamente' AS mensaje;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_EliminarProduccion
DELIMITER //
CREATE PROCEDURE `sp_EliminarProduccion`(
    IN p_id INT
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    IF NOT EXISTS (
        SELECT 1 FROM produccion
        WHERE cod_produccion = p_id
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La produccion no existe';
    END IF;

    DELETE FROM produccion
    WHERE cod_produccion = p_id;

    COMMIT;

    SELECT 'Produccion eliminada correctamente' AS mensaje;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_EliminarTalento
DELIMITER //
CREATE PROCEDURE `sp_EliminarTalento`(
    IN p_cod_talento INT
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    IF NOT EXISTS (
        SELECT 1 FROM talento
        WHERE cod_talento = p_cod_talento
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El talento indicado no existe';
    END IF;

    DELETE FROM talento
    WHERE cod_talento = p_cod_talento;

    COMMIT;
    SELECT 'Talento eliminado correctamente' AS mensaje;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_InsertarEquipo
DELIMITER //
CREATE PROCEDURE `sp_InsertarEquipo`(
    IN p_num_inventario VARCHAR(30),
    IN p_categoria VARCHAR(50),
    IN p_marca VARCHAR(50),
    IN p_modelo VARCHAR(50),
    IN p_caracteristicas_tecnicas TEXT,
    IN p_fecha_adquisicion DATE,
    IN p_valor DECIMAL(10,2),
    IN p_estado VARCHAR(30),
    IN p_disponibilidad VARCHAR(30),
    IN p_seguro VARCHAR(100),
    IN p_mantenimientos_programados DATE
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    IF p_num_inventario IS NULL OR TRIM(p_num_inventario) = '' THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El numero de inventario es obligatorio';
    END IF;

    IF p_categoria IS NULL OR TRIM(p_categoria) = '' THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La categoria es obligatoria';
    END IF;

    IF p_valor IS NOT NULL AND p_valor < 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El valor no puede ser negativo';
    END IF;

    INSERT INTO equipo_tecnico(
        num_inventario, categoria, marca, modelo,
        caracteristicas_tecnicas, fecha_adquisicion,
        valor, estado, disponibilidad, seguro,
        mantenimientos_programados
    )
    VALUES(
        p_num_inventario, p_categoria, p_marca, p_modelo,
        p_caracteristicas_tecnicas, p_fecha_adquisicion,
        p_valor, p_estado, p_disponibilidad, p_seguro,
        p_mantenimientos_programados
    );

    COMMIT;

    SELECT p_num_inventario AS equipo_creado;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_InsertarEscena
DELIMITER //
CREATE PROCEDURE `sp_InsertarEscena`(
    IN p_num_escena INT,
    IN p_cod_produccion INT,
    IN p_cod_localizacion INT,
    IN p_guion_asociado TEXT,
    IN p_descripcion TEXT,
    IN p_personajes_involucrados TEXT,
    IN p_tiempo_estimado TIME,
    IN p_complejidad_tecnica VARCHAR(50),
    IN p_necesidades_especiales TEXT,
    IN p_estado VARCHAR(30)
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    IF NOT EXISTS (
        SELECT 1 FROM produccion
        WHERE cod_produccion = p_cod_produccion
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La produccion indicada no existe';
    END IF;

    IF p_cod_localizacion IS NOT NULL AND NOT EXISTS (
        SELECT 1 FROM localizaciones
        WHERE cod_localizacion = p_cod_localizacion
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La localizacion indicada no existe';
    END IF;

    INSERT INTO escenas (
        num_escena, cod_produccion, cod_localizacion,
        guion_asociado, descripcion, personajes_involucrados,
        tiempo_estimado, complejidad_tecnica,
        necesidades_especiales, estado
    )
    VALUES (
        p_num_escena, p_cod_produccion, p_cod_localizacion,
        p_guion_asociado, p_descripcion, p_personajes_involucrados,
        p_tiempo_estimado, p_complejidad_tecnica,
        p_necesidades_especiales, p_estado
    );

    COMMIT;

    SELECT LAST_INSERT_ID() AS id_escena,
           'Escena registrada correctamente' AS mensaje;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_InsertarLocalizacion
DELIMITER //
CREATE PROCEDURE `sp_InsertarLocalizacion`(
    IN p_nombre VARCHAR(100),
    IN p_direccion VARCHAR(150),
    IN p_coordenadas VARCHAR(50),
    IN p_tipo VARCHAR(30),
    IN p_propietario VARCHAR(100),
    IN p_caracteristicas TEXT,
    IN p_permisos_necesarios VARCHAR(100),
    IN p_costo DECIMAL(10,2),
    IN p_limitaciones_uso TEXT,
    IN p_facilidades TEXT,
    IN p_accesibilidad VARCHAR(20)
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    IF p_nombre IS NULL OR TRIM(p_nombre) = '' THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El nombre de la localizacion es obligatorio';
    END IF;

    IF p_costo IS NOT NULL AND p_costo < 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El costo no puede ser negativo';
    END IF;

    INSERT INTO localizaciones (
        nombre, direccion, coordenadas, tipo, propietario,
        caracteristicas, permisos_necesarios, costo,
        limitaciones_uso, facilidades, accesibilidad
    )
    VALUES (
        p_nombre, p_direccion, p_coordenadas, p_tipo, p_propietario,
        p_caracteristicas, p_permisos_necesarios, p_costo,
        p_limitaciones_uso, p_facilidades, p_accesibilidad
    );

    SELECT LAST_INSERT_ID() AS cod_localizacion_creada;

    COMMIT;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_InsertarPersonal
DELIMITER //
CREATE PROCEDURE `sp_InsertarPersonal`(
    IN p_nombres VARCHAR(100),
    IN p_apellidos VARCHAR(100),
    IN p_especialidad VARCHAR(50),
    IN p_experiencia_previa VARCHAR(100),
    IN p_portfolio TEXT,
    IN p_disponibilidad VARCHAR(30),
    IN p_tarifa_diaria DECIMAL(10,2),
    IN p_contacto VARCHAR(100)
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    IF p_nombres IS NULL OR TRIM(p_nombres) = ''
       OR p_apellidos IS NULL OR TRIM(p_apellidos) = '' THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Nombres y apellidos son obligatorios';
    END IF;

    IF p_tarifa_diaria IS NOT NULL AND p_tarifa_diaria < 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La tarifa no puede ser negativa';
    END IF;

    INSERT INTO personal(
        nombres, apellidos, especialidad, experiencia_previa,
        portfolio, disponibilidad, tarifa_diaria, contacto
    )
    VALUES(
        p_nombres, p_apellidos, p_especialidad, p_experiencia_previa,
        p_portfolio, p_disponibilidad, p_tarifa_diaria, p_contacto
    );

    SELECT LAST_INSERT_ID() AS cod_personal_creado;

    COMMIT;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_InsertarPlanRodaje
DELIMITER //
CREATE PROCEDURE `sp_InsertarPlanRodaje`(
    IN p_cod_produccion INT,
    IN p_cod_localizacion INT,
    IN p_dia_rodaje INT,
    IN p_fecha DATE,
    IN p_horario_inicio TIME,
    IN p_horario_fin TIME,
    IN p_escenas_programadas VARCHAR(100),
    IN p_personajes_requeridos TEXT,
    IN p_equipo_tecnico_asignado TEXT,
    IN p_equipamiento_necesario TEXT,
    IN p_requerimientos_especiales TEXT,
    IN p_plan_contingencia TEXT
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    IF NOT EXISTS (
        SELECT 1 FROM produccion
        WHERE cod_produccion = p_cod_produccion
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La produccion indicada no existe';
    END IF;

    IF NOT EXISTS (
        SELECT 1 FROM localizaciones
        WHERE cod_localizacion = p_cod_localizacion
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La localizacion indicada no existe';
    END IF;

    INSERT INTO plan_rodaje (
        cod_produccion, cod_localizacion, dia_rodaje, fecha,
        horario_inicio, horario_fin, escenas_programadas,
        personajes_requeridos, equipo_tecnico_asignado,
        equipamiento_necesario, requerimientos_especiales,
        plan_contingencia
    )
    VALUES (
        p_cod_produccion, p_cod_localizacion, p_dia_rodaje, p_fecha,
        p_horario_inicio, p_horario_fin, p_escenas_programadas,
        p_personajes_requeridos, p_equipo_tecnico_asignado,
        p_equipamiento_necesario, p_requerimientos_especiales,
        p_plan_contingencia
    );

    COMMIT;

    SELECT LAST_INSERT_ID() AS cod_plan,
           'Plan de rodaje registrado correctamente' AS mensaje;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_InsertarProduccion
DELIMITER //
CREATE PROCEDURE `sp_InsertarProduccion`(
    IN p_titulo VARCHAR(150),
    IN p_tipo VARCHAR(50),
    IN p_genero VARCHAR(50),
    IN p_cliente_financiador VARCHAR(100),
    IN p_director VARCHAR(100),
    IN p_productor_ejecutivo VARCHAR(100),
    IN p_presupuesto DECIMAL(12,2),
    IN p_fecha_inicio DATE,
    IN p_duracion VARCHAR(50),
    IN p_etapa VARCHAR(50),
    IN p_estado VARCHAR(50)
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    IF p_titulo IS NULL OR TRIM(p_titulo) = ''
       OR p_tipo IS NULL OR TRIM(p_tipo) = ''
       OR p_presupuesto IS NULL OR p_presupuesto <= 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Titulo, tipo y presupuesto valido son obligatorios';
    END IF;

    INSERT INTO produccion (
        titulo, tipo, genero, cliente_financiador,
        director, productor_ejecutivo, presupuesto_asignado,
        fecha_inicio, duracion_estimada, etapa_actual, estado
    )
    VALUES (
        p_titulo, p_tipo, p_genero, p_cliente_financiador,
        p_director, p_productor_ejecutivo, p_presupuesto,
        p_fecha_inicio, p_duracion, p_etapa, p_estado
    );

    COMMIT;

    SELECT LAST_INSERT_ID() AS cod_produccion,
           'Produccion creada correctamente' AS mensaje;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_InsertarTalento
DELIMITER //
CREATE PROCEDURE `sp_InsertarTalento`(
    IN p_nombres VARCHAR(100),
    IN p_apellidos VARCHAR(100),
    IN p_doc_identidad VARCHAR(20),
    IN p_fecha_nacimiento DATE,
    IN p_representante VARCHAR(100),
    IN p_caracteristicas_fisicas TEXT,
    IN p_habilidades_especiales TEXT,
    IN p_trabajos_previos TEXT,
    IN p_disponibilidad VARCHAR(30),
    IN p_categoria_sindical VARCHAR(50),
    IN p_cache DECIMAL(10,2),
    IN p_ruta_fotografia VARCHAR(255)
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    IF EXISTS (
        SELECT 1 FROM talento
        WHERE doc_identidad = p_doc_identidad
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Ya existe un talento con ese documento';
    END IF;

    INSERT INTO talento (
        nombres, apellidos, doc_identidad, fecha_nacimiento,
        representante, caracteristicas_fisicas, habilidades_especiales,
        trabajos_previos, disponibilidad, categoria_sindical,
        cache, ruta_fotografia
    )
    VALUES (
        p_nombres, p_apellidos, p_doc_identidad, p_fecha_nacimiento,
        p_representante, p_caracteristicas_fisicas, p_habilidades_especiales,
        p_trabajos_previos, p_disponibilidad, p_categoria_sindical,
        p_cache, p_ruta_fotografia
    );

    COMMIT;
    SELECT LAST_INSERT_ID() AS cod_talento,
           'Talento registrado correctamente' AS mensaje;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_ListarEquipos
DELIMITER //
CREATE PROCEDURE `sp_ListarEquipos`()
BEGIN
    SELECT *
    FROM equipo_tecnico
    ORDER BY num_inventario;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_ListarEscenas
DELIMITER //
CREATE PROCEDURE `sp_ListarEscenas`()
BEGIN
    SELECT *
    FROM escenas
    ORDER BY id_escena;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_ListarLocalizaciones
DELIMITER //
CREATE PROCEDURE `sp_ListarLocalizaciones`()
BEGIN
    SELECT *
    FROM localizaciones
    ORDER BY cod_localizacion;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_ListarPersonal
DELIMITER //
CREATE PROCEDURE `sp_ListarPersonal`()
BEGIN
    SELECT *
    FROM personal
    ORDER BY cod_personal;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_ListarPlanesRodaje
DELIMITER //
CREATE PROCEDURE `sp_ListarPlanesRodaje`()
BEGIN
    SELECT *
    FROM plan_rodaje
    ORDER BY cod_plan;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_ListarProducciones
DELIMITER //
CREATE PROCEDURE `sp_ListarProducciones`()
BEGIN
    SELECT *
    FROM produccion
    ORDER BY cod_produccion;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_ListarTalentos
DELIMITER //
CREATE PROCEDURE `sp_ListarTalentos`()
BEGIN
    SELECT *
    FROM talento
    ORDER BY cod_talento;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_ObtenerEquipo
DELIMITER //
CREATE PROCEDURE `sp_ObtenerEquipo`(
    IN p_num_inventario VARCHAR(30)
)
BEGIN
    SELECT *
    FROM equipo_tecnico
    WHERE num_inventario = p_num_inventario;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_ObtenerEscena
DELIMITER //
CREATE PROCEDURE `sp_ObtenerEscena`(
    IN p_id_escena INT
)
BEGIN
    SELECT *
    FROM escenas
    WHERE id_escena = p_id_escena;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_ObtenerLocalizacion
DELIMITER //
CREATE PROCEDURE `sp_ObtenerLocalizacion`(
    IN p_cod_localizacion INT
)
BEGIN
    SELECT *
    FROM localizaciones
    WHERE cod_localizacion = p_cod_localizacion;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_ObtenerPersonal
DELIMITER //
CREATE PROCEDURE `sp_ObtenerPersonal`(
    IN p_cod_personal INT
)
BEGIN
    SELECT *
    FROM personal
    WHERE cod_personal = p_cod_personal;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_ObtenerPlanRodaje
DELIMITER //
CREATE PROCEDURE `sp_ObtenerPlanRodaje`(
    IN p_cod_plan INT
)
BEGIN
    SELECT *
    FROM plan_rodaje
    WHERE cod_plan = p_cod_plan;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_ObtenerProduccion
DELIMITER //
CREATE PROCEDURE `sp_ObtenerProduccion`(
    IN p_id INT
)
BEGIN
    SELECT *
    FROM produccion
    WHERE cod_produccion = p_id;
END//
DELIMITER ;

-- Volcando estructura para procedimiento imagenes_creativas.sp_ObtenerTalento
DELIMITER //
CREATE PROCEDURE `sp_ObtenerTalento`(
    IN p_cod_talento INT
)
BEGIN
    SELECT *
    FROM talento
    WHERE cod_talento = p_cod_talento;
END//
DELIMITER ;

-- Volcando estructura para tabla imagenes_creativas.talento
CREATE TABLE IF NOT EXISTS `talento` (
  `cod_talento` int(11) NOT NULL AUTO_INCREMENT,
  `nombres` varchar(100) NOT NULL,
  `apellidos` varchar(100) NOT NULL,
  `doc_identidad` varchar(20) NOT NULL,
  `fecha_nacimiento` date DEFAULT NULL,
  `representante` varchar(100) DEFAULT NULL,
  `caracteristicas_fisicas` text DEFAULT NULL,
  `habilidades_especiales` text DEFAULT NULL,
  `trabajos_previos` text DEFAULT NULL,
  `disponibilidad` varchar(30) DEFAULT NULL,
  `categoria_sindical` varchar(50) DEFAULT NULL,
  `cache` decimal(10,2) DEFAULT NULL,
  `ruta_fotografia` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`cod_talento`),
  UNIQUE KEY `doc_identidad` (`doc_identidad`),
  UNIQUE KEY `idx_talento_doc` (`doc_identidad`)
) ENGINE=InnoDB AUTO_INCREMENT=12 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para vista imagenes_creativas.v_asignacionpersonalcreativo
-- Creando tabla temporal para superar errores de dependencia de VIEW
CREATE TABLE `v_asignacionpersonalcreativo` (
	`cod_plan` INT(11) NOT NULL,
	`cod_produccion` INT(11) NOT NULL,
	`produccion` VARCHAR(1) NOT NULL COLLATE 'utf8mb4_general_ci',
	`director` VARCHAR(1) NULL COLLATE 'utf8mb4_general_ci',
	`productor_ejecutivo` VARCHAR(1) NULL COLLATE 'utf8mb4_general_ci',
	`fecha` DATE NOT NULL,
	`dia_rodaje` INT(11) NOT NULL,
	`escenas_programadas` VARCHAR(1) NULL COLLATE 'utf8mb4_general_ci',
	`personal_tecnico_creativo_asignado` TEXT NULL COLLATE 'utf8mb4_general_ci',
	`equipo_tecnico_necesario` TEXT NULL COLLATE 'utf8mb4_general_ci',
	`personajes_requeridos` TEXT NULL COLLATE 'utf8mb4_general_ci'
) ENGINE=MyISAM;

-- Volcando estructura para vista imagenes_creativas.v_disponibilidadequipotecnico
-- Creando tabla temporal para superar errores de dependencia de VIEW
CREATE TABLE `v_disponibilidadequipotecnico` (
	`num_inventario` VARCHAR(1) NOT NULL COLLATE 'utf8mb4_general_ci',
	`categoria` VARCHAR(1) NOT NULL COLLATE 'utf8mb4_general_ci',
	`marca` VARCHAR(1) NULL COLLATE 'utf8mb4_general_ci',
	`modelo` VARCHAR(1) NULL COLLATE 'utf8mb4_general_ci',
	`caracteristicas_tecnicas` TEXT NULL COLLATE 'utf8mb4_general_ci',
	`fecha_adquisicion` DATE NULL,
	`valor` DECIMAL(10,2) NULL,
	`estado` VARCHAR(1) NULL COLLATE 'utf8mb4_general_ci',
	`disponibilidad` VARCHAR(1) NULL COLLATE 'utf8mb4_general_ci',
	`seguro` VARCHAR(1) NULL COLLATE 'utf8mb4_general_ci',
	`mantenimientos_programados` DATE NULL,
	`estado_disponibilidad` VARCHAR(1) NULL COLLATE 'utf8mb4_general_ci'
) ENGINE=MyISAM;

-- Volcando estructura para vista imagenes_creativas.v_estadopostproduccion
-- Creando tabla temporal para superar errores de dependencia de VIEW
CREATE TABLE `v_estadopostproduccion` (
	`cod_proceso` INT(11) NOT NULL,
	`cod_produccion` INT(11) NOT NULL,
	`produccion` VARCHAR(1) NOT NULL COLLATE 'utf8mb4_general_ci',
	`tipo` VARCHAR(1) NOT NULL COLLATE 'utf8mb4_general_ci',
	`etapa_actual` VARCHAR(1) NULL COLLATE 'utf8mb4_general_ci',
	`tipo_proceso` VARCHAR(1) NOT NULL COLLATE 'utf8mb4_general_ci',
	`responsable` VARCHAR(1) NULL COLLATE 'utf8mb4_general_ci',
	`fecha_inicio` DATE NULL,
	`fecha_fin_planificada` DATE NULL,
	`porcentaje_completado` DECIMAL(5,2) NULL,
	`material_utilizado` TEXT NULL COLLATE 'utf8mb4_general_ci',
	`software` VARCHAR(1) NULL COLLATE 'utf8mb4_general_ci',
	`versiones_generadas` VARCHAR(1) NULL COLLATE 'utf8mb4_general_ci',
	`aprobaciones_necesarias` TEXT NULL COLLATE 'utf8mb4_general_ci',
	`estado` VARCHAR(1) NULL COLLATE 'utf8mb4_general_ci'
) ENGINE=MyISAM;

-- Volcando estructura para vista imagenes_creativas.v_materialgrabadoporproduccion
-- Creando tabla temporal para superar errores de dependencia de VIEW
CREATE TABLE `v_materialgrabadoporproduccion` (
	`cod_material` INT(11) NOT NULL,
	`cod_produccion` INT(11) NOT NULL,
	`produccion` VARCHAR(1) NOT NULL COLLATE 'utf8mb4_general_ci',
	`id_escena` INT(11) NOT NULL,
	`num_escena` INT(11) NOT NULL,
	`descripcion_escena` TEXT NULL COLLATE 'utf8mb4_general_ci',
	`cod_plan` INT(11) NULL,
	`toma` INT(11) NOT NULL,
	`duracion` TIME NULL,
	`formato` VARCHAR(1) NULL COLLATE 'utf8mb4_general_ci',
	`resolucion` VARCHAR(1) NULL COLLATE 'utf8mb4_general_ci',
	`camara_utilizada` VARCHAR(1) NULL COLLATE 'utf8mb4_general_ci',
	`tarjeta_disco` VARCHAR(1) NULL COLLATE 'utf8mb4_general_ci',
	`timecode_inicio` VARCHAR(1) NULL COLLATE 'utf8mb4_general_ci',
	`timecode_fin` VARCHAR(1) NULL COLLATE 'utf8mb4_general_ci',
	`audio_asociado` VARCHAR(1) NULL COLLATE 'utf8mb4_general_ci',
	`observaciones_director` TEXT NULL COLLATE 'utf8mb4_general_ci',
	`estado_material` VARCHAR(1) NULL COLLATE 'utf8mb4_general_ci'
) ENGINE=MyISAM;

-- Volcando estructura para vista imagenes_creativas.v_planrodajediario
-- Creando tabla temporal para superar errores de dependencia de VIEW
CREATE TABLE `v_planrodajediario` (
	`cod_plan` INT(11) NOT NULL,
	`cod_produccion` INT(11) NOT NULL,
	`produccion` VARCHAR(1) NOT NULL COLLATE 'utf8mb4_general_ci',
	`dia_rodaje` INT(11) NOT NULL,
	`fecha` DATE NOT NULL,
	`horario_inicio` TIME NULL,
	`horario_fin` TIME NULL,
	`cod_localizacion` INT(11) NULL,
	`localizacion` VARCHAR(1) NULL COLLATE 'utf8mb4_general_ci',
	`escenas_programadas` VARCHAR(1) NULL COLLATE 'utf8mb4_general_ci',
	`personajes_requeridos` TEXT NULL COLLATE 'utf8mb4_general_ci',
	`equipo_tecnico_asignado` TEXT NULL COLLATE 'utf8mb4_general_ci',
	`equipamiento_necesario` TEXT NULL COLLATE 'utf8mb4_general_ci',
	`requerimientos_especiales` TEXT NULL COLLATE 'utf8mb4_general_ci',
	`plan_contingencia` TEXT NULL COLLATE 'utf8mb4_general_ci'
) ENGINE=MyISAM;

-- Volcando estructura para disparador imagenes_creativas.TR_ActualizarDisponibilidadEquipos_AD
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
CREATE TRIGGER TR_ActualizarDisponibilidadEquipos_AD
AFTER DELETE ON asignacion_equipo
FOR EACH ROW
BEGIN
    IF NOT EXISTS (
        SELECT 1
        FROM asignacion_equipo
        WHERE num_inventario = OLD.num_inventario
          AND estado = 'asignado'
          AND CURRENT_DATE BETWEEN fecha_inicio AND fecha_fin
    ) THEN

        UPDATE equipo_tecnico
        SET disponibilidad = 'disponible'
        WHERE num_inventario = OLD.num_inventario;

    END IF;
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Volcando estructura para disparador imagenes_creativas.TR_ActualizarDisponibilidadEquipos_AI
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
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
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Volcando estructura para disparador imagenes_creativas.TR_ActualizarDisponibilidadEquipos_AU
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
CREATE TRIGGER TR_ActualizarDisponibilidadEquipos_AU
AFTER UPDATE ON asignacion_equipo
FOR EACH ROW
BEGIN
    IF OLD.num_inventario <> NEW.num_inventario THEN

        IF NOT EXISTS (
            SELECT 1
            FROM asignacion_equipo
            WHERE num_inventario = OLD.num_inventario
              AND estado = 'asignado'
              AND CURRENT_DATE BETWEEN fecha_inicio AND fecha_fin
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
        FROM asignacion_equipo
        WHERE num_inventario = NEW.num_inventario
          AND estado = 'asignado'
          AND CURRENT_DATE BETWEEN fecha_inicio AND fecha_fin
    ) THEN

        UPDATE equipo_tecnico
        SET disponibilidad = 'disponible'
        WHERE num_inventario = NEW.num_inventario;

    END IF;
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Volcando estructura para disparador imagenes_creativas.TR_ActualizarEstadoProduccion_AI
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
CREATE TRIGGER TR_ActualizarEstadoProduccion_AI
AFTER INSERT ON escenas
FOR EACH ROW
BEGIN
    DECLARE v_total INT DEFAULT 0;
    DECLARE v_completadas INT DEFAULT 0;
    DECLARE v_en_proceso INT DEFAULT 0;

    SELECT COUNT(*),
           COALESCE(SUM(
               LOWER(estado) IN
               ('completada','completado','finalizada','finalizado')
           ), 0),
           COALESCE(SUM(
               LOWER(estado) IN
               ('en proceso','en_proceso','rodaje')
           ), 0)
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
          AND LOWER(COALESCE(estado, '')) <> 'finalizado';

    END IF;
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Volcando estructura para disparador imagenes_creativas.TR_ActualizarEstadoProduccion_AU
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
CREATE TRIGGER TR_ActualizarEstadoProduccion_AU
AFTER UPDATE ON escenas
FOR EACH ROW
BEGIN
    DECLARE v_total INT DEFAULT 0;
    DECLARE v_completadas INT DEFAULT 0;
    DECLARE v_en_proceso INT DEFAULT 0;

    SELECT COUNT(*),
           COALESCE(SUM(
               LOWER(estado) IN
               ('completada','completado','finalizada','finalizado')
           ), 0),
           COALESCE(SUM(
               LOWER(estado) IN
               ('en proceso','en_proceso','rodaje')
           ), 0)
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
          AND LOWER(COALESCE(estado, '')) <> 'finalizado';

    END IF;
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Volcando estructura para disparador imagenes_creativas.TR_ControlarVersionesMaterial_AU
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
CREATE TRIGGER TR_ControlarVersionesMaterial_AU
AFTER UPDATE ON postproduccion
FOR EACH ROW
BEGIN
    IF NOT (OLD.versiones_generadas <=> NEW.versiones_generadas) THEN

        INSERT INTO historial_versiones_material
        (cod_proceso, cod_produccion,
         version_anterior, version_nueva)
        VALUES
        (NEW.cod_proceso, NEW.cod_produccion,
         OLD.versiones_generadas, NEW.versiones_generadas);

    END IF;
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Volcando estructura para disparador imagenes_creativas.TR_RegistrarHistorialLocalizacion_AI
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
CREATE TRIGGER TR_RegistrarHistorialLocalizacion_AI
AFTER INSERT ON plan_rodaje
FOR EACH ROW
BEGIN
    INSERT INTO historial_localizacion
    (cod_localizacion, cod_produccion, cod_plan,
     fecha_uso, detalle)
    VALUES
    (NEW.cod_localizacion, NEW.cod_produccion, NEW.cod_plan,
     NEW.fecha, 'Uso de localizacion registrado al crear el plan');
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Volcando estructura para disparador imagenes_creativas.TR_RegistrarHistorialLocalizacion_AU
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
CREATE TRIGGER TR_RegistrarHistorialLocalizacion_AU
AFTER UPDATE ON plan_rodaje
FOR EACH ROW
BEGIN
    IF OLD.cod_localizacion <> NEW.cod_localizacion
       OR OLD.fecha <> NEW.fecha THEN

        INSERT INTO historial_localizacion
        (cod_localizacion, cod_produccion, cod_plan,
         fecha_uso, detalle)
        VALUES
        (NEW.cod_localizacion, NEW.cod_produccion, NEW.cod_plan,
         NEW.fecha, 'Cambio de localizacion o fecha del plan');

    END IF;
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Volcando estructura para disparador imagenes_creativas.TR_VerificarPresupuestoProduccion_BI
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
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
        SET MESSAGE_TEXT =
        'El gasto supera el presupuesto asignado a la produccion.';
    END IF;
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Volcando estructura para disparador imagenes_creativas.TR_VerificarPresupuestoProduccion_BU
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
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
        SET MESSAGE_TEXT =
        'La actualizacion supera el presupuesto de la produccion.';
    END IF;
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Eliminando tabla temporal y crear estructura final de VIEW
DROP TABLE IF EXISTS `v_asignacionpersonalcreativo`;
CREATE ALGORITHM=UNDEFINED SQL SECURITY DEFINER VIEW `v_asignacionpersonalcreativo` AS SELECT
    pr.cod_plan,
    pr.cod_produccion,
    p.titulo AS produccion,
    p.director,
    p.productor_ejecutivo,
    pr.fecha,
    pr.dia_rodaje,
    pr.escenas_programadas,
    pr.equipo_tecnico_asignado AS personal_tecnico_creativo_asignado,
    pr.equipamiento_necesario AS equipo_tecnico_necesario,
    pr.personajes_requeridos
FROM plan_rodaje pr
INNER JOIN produccion p
    ON pr.cod_produccion = p.cod_produccion
;

-- Eliminando tabla temporal y crear estructura final de VIEW
DROP TABLE IF EXISTS `v_disponibilidadequipotecnico`;
CREATE ALGORITHM=UNDEFINED SQL SECURITY DEFINER VIEW `v_disponibilidadequipotecnico` AS SELECT
    num_inventario,
    categoria,
    marca,
    modelo,
    caracteristicas_tecnicas,
    fecha_adquisicion,
    valor,
    estado,
    disponibilidad,
    seguro,
    mantenimientos_programados,
    CASE
        WHEN LOWER(TRIM(disponibilidad)) = 'disponible'
            THEN 'Disponible'
        WHEN LOWER(TRIM(disponibilidad)) = 'en uso'
            THEN 'En uso'
        ELSE 'No disponible'
    END AS estado_disponibilidad
FROM equipo_tecnico
;

-- Eliminando tabla temporal y crear estructura final de VIEW
DROP TABLE IF EXISTS `v_estadopostproduccion`;
CREATE ALGORITHM=UNDEFINED SQL SECURITY DEFINER VIEW `v_estadopostproduccion` AS SELECT
    pp.cod_proceso,
    pp.cod_produccion,
    p.titulo AS produccion,
    p.tipo,
    p.etapa_actual,
    pp.tipo_proceso,
    pp.responsable,
    pp.fecha_inicio,
    pp.fecha_fin_planificada,
    pp.porcentaje_completado,
    pp.material_utilizado,
    pp.software,
    pp.versiones_generadas,
    pp.aprobaciones_necesarias,
    pp.estado
FROM postproduccion pp
INNER JOIN produccion p
    ON pp.cod_produccion = p.cod_produccion
;

-- Eliminando tabla temporal y crear estructura final de VIEW
DROP TABLE IF EXISTS `v_materialgrabadoporproduccion`;
CREATE ALGORITHM=UNDEFINED SQL SECURITY DEFINER VIEW `v_materialgrabadoporproduccion` AS SELECT
    mg.cod_material,
    mg.cod_produccion,
    p.titulo AS produccion,
    mg.id_escena,
    e.num_escena,
    e.descripcion AS descripcion_escena,
    mg.cod_plan,
    mg.toma,
    mg.duracion,
    mg.formato,
    mg.resolucion,
    mg.camara_utilizada,
    mg.tarjeta_disco,
    mg.timecode_inicio,
    mg.timecode_fin,
    mg.audio_asociado,
    mg.observaciones_director,
    mg.calificacion AS estado_material
FROM material_grabado mg
INNER JOIN produccion p
    ON mg.cod_produccion = p.cod_produccion
INNER JOIN escenas e
    ON mg.id_escena = e.id_escena
;

-- Eliminando tabla temporal y crear estructura final de VIEW
DROP TABLE IF EXISTS `v_planrodajediario`;
CREATE ALGORITHM=UNDEFINED SQL SECURITY DEFINER VIEW `v_planrodajediario` AS SELECT
    pr.cod_plan,
    pr.cod_produccion,
    p.titulo AS produccion,
    pr.dia_rodaje,
    pr.fecha,
    pr.horario_inicio,
    pr.horario_fin,
    l.cod_localizacion,
    l.nombre AS localizacion,
    pr.escenas_programadas,
    pr.personajes_requeridos,
    pr.equipo_tecnico_asignado,
    pr.equipamiento_necesario,
    pr.requerimientos_especiales,
    pr.plan_contingencia
FROM plan_rodaje pr
INNER JOIN produccion p
    ON pr.cod_produccion = p.cod_produccion
LEFT JOIN localizaciones l
    ON pr.cod_localizacion = l.cod_localizacion
;

/*!40103 SET TIME_ZONE=IFNULL(@OLD_TIME_ZONE, 'system') */;
/*!40101 SET SQL_MODE=IFNULL(@OLD_SQL_MODE, '') */;
/*!40014 SET FOREIGN_KEY_CHECKS=IFNULL(@OLD_FOREIGN_KEY_CHECKS, 1) */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40111 SET SQL_NOTES=IFNULL(@OLD_SQL_NOTES, 1) */;
