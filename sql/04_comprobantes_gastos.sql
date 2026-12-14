
-- ============================================================
-- MEDIAPRO MVC
-- ARCHIVO: 04_comprobantes_gastos.sql
-- MODULO: COMPROBANTES DE GASTOS
-- COMPATIBILIDAD: MariaDB 10.4
-- ============================================================

USE imagenes_creativas;

-- ============================================================
-- 1. CATALOGO DE CONCEPTOS DE GASTO
-- El precio unitario se consulta desde esta tabla.
-- ============================================================

CREATE TABLE IF NOT EXISTS catalogo_conceptos_gasto (
    id_concepto INT NOT NULL AUTO_INCREMENT,
    nombre VARCHAR(150) NOT NULL,
    descripcion VARCHAR(255) NULL,
    precio_unitario DECIMAL(12,2) NOT NULL DEFAULT 0.00,
    activo TINYINT(1) NOT NULL DEFAULT 1,
    fecha_creacion TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    PRIMARY KEY (id_concepto),
    UNIQUE KEY uk_concepto_nombre (nombre),

    CONSTRAINT chk_concepto_precio
        CHECK (precio_unitario >= 0)
) ENGINE=InnoDB
  DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_general_ci;


-- ============================================================
-- 2. TABLA MAESTRA: COMPROBANTE DE GASTOS
-- ============================================================

CREATE TABLE IF NOT EXISTS comprobante_gastos (
    id_comprobante INT NOT NULL AUTO_INCREMENT,
    cod_produccion INT NOT NULL,
    cod_plan INT NULL,
    cod_personal INT NULL,
    fecha DATE NOT NULL,
    observaciones VARCHAR(500) NULL,
    subtotal DECIMAL(14,2) NOT NULL DEFAULT 0.00,
    total DECIMAL(14,2) NOT NULL DEFAULT 0.00,
    estado VARCHAR(30) NOT NULL DEFAULT 'Registrado',
    fecha_creacion TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    PRIMARY KEY (id_comprobante),

    KEY idx_comprobante_produccion (cod_produccion),
    KEY idx_comprobante_plan (cod_plan),
    KEY idx_comprobante_personal (cod_personal),
    KEY idx_comprobante_fecha (fecha),

    CONSTRAINT fk_comprobante_produccion
        FOREIGN KEY (cod_produccion)
        REFERENCES produccion (cod_produccion),

    CONSTRAINT fk_comprobante_plan
        FOREIGN KEY (cod_plan)
        REFERENCES plan_rodaje (cod_plan),

    CONSTRAINT fk_comprobante_personal
        FOREIGN KEY (cod_personal)
        REFERENCES personal (cod_personal)

) ENGINE=InnoDB
  DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_general_ci;


-- ============================================================
-- 3. TABLA DETALLE: LINEAS DEL COMPROBANTE
-- Se conserva el precio aplicado al momento de la operación.
-- Cada línea queda relacionada con gastos_produccion.
-- ============================================================

CREATE TABLE IF NOT EXISTS detalle_comprobante_gastos (
    id_detalle INT NOT NULL AUTO_INCREMENT,
    id_comprobante INT NOT NULL,
    id_concepto INT NOT NULL,
    cantidad DECIMAL(12,2) NOT NULL,
    precio_unitario DECIMAL(12,2) NOT NULL,
    subtotal DECIMAL(14,2) NOT NULL,
    id_gasto INT NOT NULL,

    PRIMARY KEY (id_detalle),

    KEY idx_detalle_comprobante (id_comprobante),
    KEY idx_detalle_concepto (id_concepto),
    KEY idx_detalle_gasto (id_gasto),

    CONSTRAINT fk_detalle_comprobante
        FOREIGN KEY (id_comprobante)
        REFERENCES comprobante_gastos (id_comprobante),

    CONSTRAINT fk_detalle_concepto
        FOREIGN KEY (id_concepto)
        REFERENCES catalogo_conceptos_gasto (id_concepto),

    CONSTRAINT fk_detalle_gasto
        FOREIGN KEY (id_gasto)
        REFERENCES gastos_produccion (id_gasto),

    CONSTRAINT chk_detalle_cantidad
        CHECK (cantidad > 0),

    CONSTRAINT chk_detalle_precio
        CHECK (precio_unitario >= 0),

    CONSTRAINT chk_detalle_subtotal
        CHECK (subtotal >= 0)

) ENGINE=InnoDB
  DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_general_ci;


-- ============================================================
-- 4. CONCEPTOS INICIALES DE PRUEBA
-- IMPORTANTE:
-- Estos precios son ilustrativos. Deben ajustarse a los
-- valores reales que maneje la productora.
-- INSERT IGNORE evita duplicar conceptos existentes.
-- ============================================================

INSERT IGNORE INTO catalogo_conceptos_gasto
(nombre, descripcion, precio_unitario, activo)
VALUES
('Transporte', 'Valor unitario ilustrativo de transporte', 50000.00, 1),
('Alimentacion', 'Valor unitario ilustrativo de alimentacion', 25000.00, 1),
('Alquiler de equipos', 'Valor unitario ilustrativo de alquiler', 150000.00, 1),
('Materiales', 'Valor unitario ilustrativo de materiales', 20000.00, 1);


-- ============================================================
-- 5. PROCEDIMIENTO: CREAR COMPROBANTE
--
-- Recibe las lineas del detalle en formato JSON:
-- [
--   {"id_concepto": 1, "cantidad": 2},
--   {"id_concepto": 2, "cantidad": 3}
-- ]
--
-- El precio siempre se obtiene desde la base de datos.
-- Registra cada gasto en gastos_produccion para conservar
-- la validacion de presupuesto mediante los triggers actuales.
-- ============================================================

DROP PROCEDURE IF EXISTS sp_CrearComprobanteGastos;

DELIMITER //

CREATE PROCEDURE sp_CrearComprobanteGastos(
    IN p_cod_produccion INT,
    IN p_cod_plan INT,
    IN p_cod_personal INT,
    IN p_fecha DATE,
    IN p_observaciones VARCHAR(500),
    IN p_detalles LONGTEXT
)
BEGIN
    DECLARE v_id_comprobante INT;
    DECLARE v_id_concepto INT;
    DECLARE v_cantidad DECIMAL(12,2);
    DECLARE v_precio DECIMAL(12,2);
    DECLARE v_subtotal DECIMAL(14,2);
    DECLARE v_total DECIMAL(14,2) DEFAULT 0.00;
    DECLARE v_i INT DEFAULT 0;
    DECLARE v_cantidad_detalles INT DEFAULT 0;
    DECLARE v_nombre_concepto VARCHAR(150);
    DECLARE v_id_gasto INT;

    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    -- Validar producción.
    IF NOT EXISTS (
        SELECT 1
        FROM produccion
        WHERE cod_produccion = p_cod_produccion
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La produccion indicada no existe.';
    END IF;

    -- Validar plan opcional y su relación con la producción.
    IF p_cod_plan IS NOT NULL AND NOT EXISTS (
        SELECT 1
        FROM plan_rodaje
        WHERE cod_plan = p_cod_plan
          AND cod_produccion = p_cod_produccion
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El plan no pertenece a la produccion seleccionada.';
    END IF;

    -- Validar responsable opcional.
    IF p_cod_personal IS NOT NULL AND NOT EXISTS (
        SELECT 1
        FROM personal
        WHERE cod_personal = p_cod_personal
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El responsable seleccionado no existe.';
    END IF;

    -- Validar fecha.
    IF p_fecha IS NULL THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La fecha del comprobante es obligatoria.';
    END IF;

    -- Validar JSON.
    IF p_detalles IS NULL OR JSON_VALID(p_detalles) = 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El detalle del comprobante no contiene JSON valido.';
    END IF;

    SET v_cantidad_detalles = JSON_LENGTH(p_detalles);

    IF v_cantidad_detalles IS NULL OR v_cantidad_detalles = 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El comprobante debe contener al menos un detalle.';
    END IF;

    START TRANSACTION;

    -- Crear encabezado.
    INSERT INTO comprobante_gastos (
        cod_produccion,
        cod_plan,
        cod_personal,
        fecha,
        observaciones,
        subtotal,
        total,
        estado
    )
    VALUES (
        p_cod_produccion,
        p_cod_plan,
        p_cod_personal,
        p_fecha,
        p_observaciones,
        0.00,
        0.00,
        'Registrado'
    );

    SET v_id_comprobante = LAST_INSERT_ID();

    -- Recorrer las líneas del detalle.
    WHILE v_i < v_cantidad_detalles DO

        SET v_id_concepto = CAST(
            JSON_UNQUOTE(
                JSON_EXTRACT(
                    p_detalles,
                    CONCAT('$[', v_i, '].id_concepto')
                )
            ) AS UNSIGNED
        );

        SET v_cantidad = CAST(
            JSON_UNQUOTE(
                JSON_EXTRACT(
                    p_detalles,
                    CONCAT('$[', v_i, '].cantidad')
                )
            ) AS DECIMAL(12,2)
        );

        IF v_id_concepto IS NULL OR v_id_concepto <= 0 THEN
            SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Una linea contiene un concepto invalido.';
        END IF;

        IF v_cantidad IS NULL OR v_cantidad <= 0 THEN
            SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'La cantidad de cada concepto debe ser mayor que cero.';
        END IF;

        -- Obtener precio y nombre directamente del catálogo.
        SELECT nombre, precio_unitario
        INTO v_nombre_concepto, v_precio
        FROM catalogo_conceptos_gasto
        WHERE id_concepto = v_id_concepto
          AND activo = 1;

        SET v_subtotal = ROUND(v_cantidad * v_precio, 2);

        -- Registrar el gasto en la tabla original.
        -- El trigger existente verifica el presupuesto.
        INSERT INTO gastos_produccion (
            cod_produccion,
            cod_plan,
            concepto,
            monto,
            fecha_gasto,
            observaciones
        )
        VALUES (
            p_cod_produccion,
            p_cod_plan,
            v_nombre_concepto,
            v_subtotal,
            p_fecha,
            LEFT(p_observaciones, 255)
        );

        SET v_id_gasto = LAST_INSERT_ID();

        -- Registrar la línea del comprobante.
        INSERT INTO detalle_comprobante_gastos (
            id_comprobante,
            id_concepto,
            cantidad,
            precio_unitario,
            subtotal,
            id_gasto
        )
        VALUES (
            v_id_comprobante,
            v_id_concepto,
            v_cantidad,
            v_precio,
            v_subtotal,
            v_id_gasto
        );

        SET v_total = v_total + v_subtotal;
        SET v_i = v_i + 1;

    END WHILE;

    -- Actualizar los totales del encabezado.
    UPDATE comprobante_gastos
    SET subtotal = v_total,
        total = v_total
    WHERE id_comprobante = v_id_comprobante;

    COMMIT;

    -- Devolver resultado.
    SELECT
        v_id_comprobante AS id_comprobante,
        v_total AS subtotal,
        v_total AS total,
        'Comprobante registrado correctamente' AS mensaje;

END//

DELIMITER ;


-- ============================================================
-- 6. PROCEDIMIENTO: CONSULTAR COMPROBANTES POR FECHAS
-- ============================================================

DROP PROCEDURE IF EXISTS sp_ConsultarComprobantesGastos;

DELIMITER //

CREATE PROCEDURE sp_ConsultarComprobantesGastos(
    IN p_fecha_inicio DATE,
    IN p_fecha_fin DATE
)
BEGIN

    IF p_fecha_inicio IS NULL OR p_fecha_fin IS NULL THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Debe indicar ambas fechas de consulta.';
    END IF;

    IF p_fecha_inicio > p_fecha_fin THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La fecha inicial no puede ser posterior a la final.';
    END IF;

    SELECT
        c.id_comprobante,
        c.fecha,
        c.cod_produccion,
        p.titulo AS produccion,
        c.cod_plan,
        c.cod_personal,
        CONCAT(
            COALESCE(pe.nombres, ''),
            ' ',
            COALESCE(pe.apellidos, '')
        ) AS responsable,
        c.subtotal,
        c.total,
        c.estado,
        c.observaciones
    FROM comprobante_gastos c
    INNER JOIN produccion p
        ON c.cod_produccion = p.cod_produccion
    LEFT JOIN personal pe
        ON c.cod_personal = pe.cod_personal
    WHERE c.fecha BETWEEN p_fecha_inicio AND p_fecha_fin
    ORDER BY c.fecha DESC, c.id_comprobante DESC;

END//

DELIMITER ;


-- ============================================================
-- 7. PROCEDIMIENTO: CONSULTAR DETALLE DE UN COMPROBANTE
-- ============================================================

DROP PROCEDURE IF EXISTS sp_ObtenerDetalleComprobanteGastos;

DELIMITER //

CREATE PROCEDURE sp_ObtenerDetalleComprobanteGastos(
    IN p_id_comprobante INT
)
BEGIN

    SELECT
        c.id_comprobante,
        c.fecha,
        p.titulo AS produccion,
        c.cod_plan,
        c.cod_personal,
        c.subtotal AS subtotal_comprobante,
        c.total AS total_comprobante,
        c.estado,
        d.id_detalle,
        d.id_concepto,
        cg.nombre AS concepto,
        d.cantidad,
        d.precio_unitario,
        d.subtotal,
        d.id_gasto
    FROM comprobante_gastos c
    INNER JOIN produccion p
        ON c.cod_produccion = p.cod_produccion
    INNER JOIN detalle_comprobante_gastos d
        ON c.id_comprobante = d.id_comprobante
    INNER JOIN catalogo_conceptos_gasto cg
        ON d.id_concepto = cg.id_concepto
    WHERE c.id_comprobante = p_id_comprobante
    ORDER BY d.id_detalle;

END//

DELIMITER ;


-- ============================================================
-- FIN DEL ARCHIVO 04_comprobantes_gastos.sql
-- ============================================================
