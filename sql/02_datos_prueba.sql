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

-- Volcando datos para la tabla imagenes_creativas.asignacion_equipo: ~0 rows (aproximadamente)

-- Volcando datos para la tabla imagenes_creativas.asignacion_personal: ~0 rows (aproximadamente)

-- Volcando datos para la tabla imagenes_creativas.distribucion_exhibicion: ~10 rows (aproximadamente)
INSERT INTO `distribucion_exhibicion` (`cod_distribucion`, `cod_produccion`, `territorio`, `plataforma`, `distribuidor`, `acuerdo_economico`, `fechas`, `mercados_objetivo`, `materiales_promocionales`, `presupuesto_marketing`, `resultados_obtenidos`) VALUES
	(1, 1, 'Latinoamerica', 'streaming', 'Netflix Latam', 'Mínimo Garantizado + 15% Royalties', '2026-08-15', 'Jovenes 18-35 años', 'Trailer HD, Poster Oficial', 150000.00, 'Proyeccion 5M vistas'),
	(2, 2, 'Global', 'TV', 'National Geographic Channel', 'Licencia Exclusiva 2 años', '2026-05-20', 'Audiencia Ecologica', 'Banner Web, Teaser 30s', 30000.00, 'Emisión Prime Time'),
	(3, 3, 'Colombia', 'TV', 'Caracol & RCN', 'Pago Unico Spots', '2026-03-15', 'Publico General', 'Spots adaptados 15s y 30s', 20000.00, 'Impacto 10M televidentes'),
	(4, 4, 'Norteamerica', 'streaming', 'HBO Max', 'Licencia Original Series', '2026-10-31', 'Fans Thriller / Drama', 'Campaña Social Media + Billboard', 300000.00, 'Proyeccion TOP 10'),
	(5, 5, 'Global', 'streaming', 'YouTube Music / Vevo', 'Royalties por Reproduccion', '2026-04-01', 'Fans Pop Music', 'TikTok Challenge Video', 10000.00, 'Goal 1M views'),
	(6, 6, 'Colombia', 'cine', 'Cine Colombia / Procinal', 'Box Office Split 50/50', '2025-11-20', 'Amantes del cine nacional', 'Afiches physical, Premiere Gala', 80000.00, '500.000 espectadores'),
	(7, 7, 'Latinoamerica', 'TV', 'Fox Sports / ESPN', 'Publicidad Pauta', '2026-03-08', 'Deportistas y Jóvenes', 'Banners Digitales', 25000.00, 'Campaña exitosa'),
	(8, 8, 'Global', 'streaming', 'Amazon Prime Video', 'Compra de Derechos Exclusivos', '2026-10-15', 'Fans Terror global', 'Kit de Prensa, Trailer 4K', 200000.00, 'Lanzamiento en Halloween'),
	(9, 9, 'Europa', 'TV', 'BBC Two / Arte TV', 'Venta Derechos Publicos', '2025-09-10', 'Documentales Naturaleza', 'Guia educativa + DVD', 50000.00, 'Premio Festival Naturaleza'),
	(10, 10, 'Global', 'cine', 'Sony Pictures Releasing', 'Distribucion Mundial Cines', '2026-12-15', 'Publico General Accion', 'Standees 3D Cines, Tour Prensa', 800000.00, 'Proyeccion Blockbuster');

-- Volcando datos para la tabla imagenes_creativas.equipo_tecnico: ~10 rows (aproximadamente)
INSERT INTO `equipo_tecnico` (`num_inventario`, `categoria`, `marca`, `modelo`, `caracteristicas_tecnicas`, `fecha_adquisicion`, `valor`, `estado`, `disponibilidad`, `seguro`, `mantenimientos_programados`) VALUES
	('EQ-001', 'camara', 'ARRI', 'Alexa Mini LF', 'Sensor Sensor 4.5K Large Format', '2023-05-10', 65000.00, 'optimo', 'disponible', 'Seguro Global AXA', '2026-06-01'),
	('EQ-002', 'iluminacion', 'Aputure', 'LS 1200d Pro', 'Luz LED 1200W de alta potencia', '2024-01-15', 4200.00, 'optimo', 'disponible', 'Seguro Sura', '2026-07-10'),
	('EQ-003', 'sonido', 'Sound Devices', 'Scorpio 32', 'Grabador de 32 canales y 36 pistas', '2022-11-20', 11000.00, 'bueno', 'disponible', 'Seguro Sura', '2026-05-15'),
	('EQ-004', 'grip', 'Jib Arm', 'Kupo KCP-950', 'Grua de camara telescópica 4m', '2021-08-05', 8500.00, 'regular', 'en uso', 'Seguro Zurich', '2026-04-20'),
	('EQ-005', 'camara', 'RED', 'V-Raptor 8K', 'Sensor 8K VV Multi-Format', '2023-09-12', 4800.00, 'optimo', 'en uso', 'Seguro AXA', '2026-08-11'),
	('EQ-006', 'iluminacion', 'ARRI', 'SkyPanel S60-C', 'Panel LED suave regulable', '2022-03-18', 6200.00, 'optimo', 'disponible', 'Seguro Sura', '2026-09-01'),
	('EQ-007', 'sonido', 'Sennheiser', 'MKH 416', 'Microfono de cañon hipercardioide', '2020-02-14', 1200.00, 'bueno', 'disponible', 'Seguro Sura', '2026-04-10'),
	('EQ-008', 'grip', 'Ronin', 'DJI RS 3 Pro', 'Gimbal estabilizador de 3 ejes', '2024-02-01', 1100.00, 'optimo', 'disponible', 'Seguro DJI', '2026-10-05'),
	('EQ-009', 'camara', 'Sony', 'FX6 Cinema Line', 'Full Frame 4K DCI', '2023-01-25', 6000.00, 'optimo', 'disponible', 'Seguro AXA', '2026-05-30'),
	('EQ-010', 'iluminacion', 'Nanlite', 'Pavotube II 30X', 'Tubo LED RGBWW 120cm', '2024-03-10', 800.00, 'optimo', 'en uso', 'Seguro Sura', '2026-11-12');

-- Volcando datos para la tabla imagenes_creativas.escenas: ~10 rows (aproximadamente)
INSERT INTO `escenas` (`id_escena`, `num_escena`, `cod_produccion`, `cod_localizacion`, `guion_asociado`, `descripcion`, `personajes_involucrados`, `tiempo_estimado`, `complejidad_tecnica`, `necesidades_especiales`, `estado`) VALUES
	(1, 1, 1, 1, 'Ext. Dia. El protagonista llega al estudio en busca de respuestas.', 'Entrada dramatica con musica en off.', 'Andres Parra, Natalia Reyes', '00:10:00', 'Media', 'Humor artificial', 'aprobada'),
	(2, 2, 1, 2, 'Ext. Noche. Persecución en el bosque bajo la lluvia.', 'Accion rapida con acrobacias.', 'Christian Tappan', '00:25:00', 'Alta', 'Efectos de lluvia y Stunts', 'pendiente'),
	(3, 1, 2, 4, 'Ext. Dia. Entrevistas a ciudadanos sobre la contaminacion.', 'Planos fijos y testimoniales.', 'Habitantes locales', '00:15:00', 'Baja', 'Ninguna', 'aprobada'),
	(4, 1, 3, 3, 'Int. Dia. Baile festivo con el producto en mesa.', 'Coreografia rapida colorida.', 'Carolina Gaitan', '00:05:00', 'Media', 'Iluminacion alta frecuencia', 'aprobada'),
	(5, 1, 4, 8, 'Int. Noche. Reunion secreta en el piso 30.', 'Dialagos de alta tension politica.', 'Julian Roman, Marlon Moreno', '00:20:00', 'Media', 'Vista panoramica nocturna', 'rodada'),
	(6, 2, 4, 5, 'Int. Dia. Interrogatorio en galpon abandonado.', 'Tension, luz tenue cenital.', 'Marlon Moreno, Paulina Davila', '00:18:00', 'Alta', 'Efectos de humo', 'pendiente'),
	(7, 1, 5, 10, 'Int. Noche. Concierto en vivo ante publico.', 'Planos secuencia moviles.', 'Flora Martinez', '00:08:00', 'Alta', 'Luces de escenario sync', 'rodada'),
	(8, 1, 6, 3, 'Int. Dia. Discusion familiar en la sala colonial.', 'Drama clasico corte plano contra plano.', 'Margarita Rosa, Manolo Cardona', '00:12:00', 'Baja', 'Maquillaje de epoca', 'aprobada'),
	(9, 1, 8, 2, 'Ext. Noche. Aparicion espectral en el sendero.', 'Terror atmosferico.', 'Natalia Reyes', '00:14:00', 'Alta', 'Proyeccion Holografica', 'pendiente'),
	(10, 1, 10, 9, 'Ext. Dia. Explosión de vehículo en el desierto.', 'Accion extrema corte multicamara.', 'Manolo Cardona, Stunts', '00:30:00', 'Alta', 'Pirotecnia y Bomberos', 'pendiente');

-- Volcando datos para la tabla imagenes_creativas.gastos_produccion: ~0 rows (aproximadamente)

-- Volcando datos para la tabla imagenes_creativas.historial_localizacion: ~0 rows (aproximadamente)

-- Volcando datos para la tabla imagenes_creativas.historial_versiones_material: ~0 rows (aproximadamente)

-- Volcando datos para la tabla imagenes_creativas.localizaciones: ~10 rows (aproximadamente)
INSERT INTO `localizaciones` (`cod_localizacion`, `nombre`, `direccion`, `coordenadas`, `tipo`, `propietario`, `caracteristicas`, `permisos_necesarios`, `costo`, `limitaciones_uso`, `facilidades`, `accesibilidad`) VALUES
	(1, 'Estudio Central 1', 'Av. Las Vegas #10-20', '6.150,-75.580', 'estudio', 'CineFilms Ltda', 'Insonorizado con parrilla de luces', 'Permiso Municipal A', 5000.00, 'Sin pirotecnia', 'Camerinos y parqueadero', 'si'),
	(2, 'Bosque Encantado', 'Vereda El Porvenir Km 5', '6.180,-75.520', 'exterior', 'Reserva Natural', 'Bosque denso y sendero', 'Permiso Ambiental', 2000.00, 'No basura', 'Zona de camping', 'no'),
	(3, 'Casa Colonial Centro', 'Calle 50 #42-15', '6.250,-75.560', 'interior', 'Familia Perez', 'Estructura siglo XIX con patio', 'Permiso Patrimonio', 3500.00, 'Cuidado con pisos de madera', 'Cocina amplia', 'si'),
	(4, 'Plaza Mayor', 'Carrera 43A #1-50', '6.200,-75.570', 'exterior', 'Alcaldia', 'Espacio abierto urbano', 'Permiso Espacio Publico', 1500.00, 'Solo horario nocturno', 'Baños publicos', 'si'),
	(5, 'Nave Industrial B', 'Zona Franca Rionegro', '6.140,-75.400', 'interior', 'Logistica S.A.', 'Galpon de 1000m2', 'Permiso Industrial', 4000.00, 'Uso obligatorio de casco', 'Energia trifasica', 'si'),
	(6, 'Playa Cristal', 'Sector Parque Tayrona', '11.300,-74.100', 'exterior', 'Parques Nacionales', 'Arena blanca y mar', 'Permiso Parques', 6000.00, 'No vehiculos a motor', 'Cabañas cercanas', 'no'),
	(7, 'Estudio Green Screen', 'Calle 30 #65-10', '6.220,-75.590', 'estudio', 'VFX Studios', 'Chroma key verde 360', 'Ninguno', 4500.00, 'Uso de calzado especial', 'Equipos VFX incluidos', 'si'),
	(8, 'Rascacielos Torre 1', 'Calle 100 #7-33', '4.680,-74.040', 'interior', 'Grupo Inmobiliario', 'Oficina ejecutiva piso 30', 'Permiso Privado', 8000.00, 'Ingreso despues de las 6pm', 'Ascensores de carga', 'si'),
	(9, 'Desierto de la Tatacoa', 'Huila Sector Norte', '3.230,-75.160', 'exterior', 'Gobernacion', 'Terreno arido y rocoso', 'Permiso Turistico', 2500.00, 'Temperaturas extremas', 'Zona de sombra movil', 'no'),
	(10, 'Teatro Municipal', 'Carrera 5 #12-20', '4.600,-74.070', 'interior', 'Ministerio de Cultura', 'Escenario clasico con palcos', 'Permiso Cultural', 7000.00, 'No alterar escenografia', 'Camerinos principales', 'si');

-- Volcando datos para la tabla imagenes_creativas.material_grabado: ~11 rows (aproximadamente)
INSERT INTO `material_grabado` (`cod_material`, `cod_produccion`, `id_escena`, `cod_plan`, `toma`, `duracion`, `formato`, `resolucion`, `camara_utilizada`, `tarjeta_disco`, `timecode_inicio`, `timecode_fin`, `audio_asociado`, `observaciones_director`, `calificacion`) VALUES
	(1, 1, 1, 1, 1, '00:02:15', 'ProRes 4444', '4K DCI', 'ARRI Alexa Mini', 'Disco SSD 1TB - A', '01:00:00:00', '01:02:15:00', 'Audio_Toma1.wav', 'Buena actuacion, repetir por enfoque', 'buena'),
	(2, 1, 1, 1, 2, '00:02:10', 'ProRes 4444', '4K DCI', 'ARRI Alexa Mini', 'Disco SSD 1TB - A', '01:05:00:00', '01:07:10:00', 'Audio_Toma2.wav', 'Toma magistral, perfecta luz', 'optima'),
	(3, 1, 2, 2, 1, '00:01:45', 'REDRAW 8K', '8K VV', 'RED V-Raptor', 'CFexpress 660GB', '02:10:00:00', '02:11:45:00', 'Audio_Toma3.wav', 'Ruido de lluvia tapo dialogo', 'descartada'),
	(4, 1, 2, 2, 2, '00:01:50', 'REDRAW 8K', '8K VV', 'RED V-Raptor', 'CFexpress 660GB', '02:15:00:00', '02:16:50:00', 'Audio_Toma4.wav', 'Excelente energia del actor', 'optima'),
	(5, 2, 3, 3, 1, '00:05:20', 'XAVC-I', '4K UHD', 'Sony FX6', 'SDXC 256GB - 1', '03:00:00:00', '03:05:20:00', 'Audio_Toma5.wav', 'Testimonio fluido', 'buena'),
	(6, 3, 4, 4, 1, '00:00:45', 'ProRes 422', '4K DCI', 'ARRI Alexa Mini', 'Disco SSD 1TB - B', '04:00:00:00', '04:00:45:00', 'Audio_Toma6.wav', 'Ritmo de baile ajustado', 'optima'),
	(7, 4, 5, 5, 1, '00:03:10', 'REDRAW 8K', '8K VV', 'RED V-Raptor', 'CFexpress 512GB', '05:10:00:00', '05:13:10:00', 'Audio_Toma7.wav', 'Sombras muy oscuras', 'descartada'),
	(8, 4, 5, 5, 2, '00:03:05', 'REDRAW 8K', '8K VV', 'RED V-Raptor', 'CFexpress 512GB', '05:20:00:00', '05:23:05:00', 'Audio_Toma8.wav', 'Intensidad actoral perfecta', 'optima'),
	(9, 5, 7, 7, 1, '00:04:12', 'XAVC-I', '4K UHD', 'Sony FX6', 'SDXC 256GB - 2', '06:00:00:00', '06:04:12:00', 'Audio_Toma9.wav', 'Sonido de bateria impecable', 'optima'),
	(10, 6, 8, 8, 1, '00:02:30', 'ProRes 4444', '4K DCI', 'ARRI Alexa Mini', 'Disco SSD 1TB - C', '07:15:00:00', '07:17:30:00', 'Audio_Toma10.wav', 'Corte por sombra no deseada', 'descartada'),
	(11, 1, 1, 11, 5, '00:03:25', 'MOV', '4K', 'ARRI Alexa', 'CARD-005', '10:15:20', '10:18:45', 'Audio sincronizado', 'Toma aprobada por el director', 'optima');

-- Volcando datos para la tabla imagenes_creativas.personal: ~10 rows (aproximadamente)
INSERT INTO `personal` (`cod_personal`, `nombres`, `apellidos`, `especialidad`, `experiencia_previa`, `portfolio`, `disponibilidad`, `tarifa_diaria`, `contacto`) VALUES
	(1, 'Carlos', 'Mendoza', 'fotografia', '10 años en cine', 'http://portfolio.com/cmendoza', 'disponible', 800.00, 'carlos.m@gmail.com'),
	(2, 'Ana', 'Gomez', 'direccion', '8 años en series', 'http://portfolio.com/anagomez', 'ocupado', 1200.00, 'ana.gomez@hotmail.com'),
	(3, 'David', 'Silva', 'sonido', '5 años en comerciales', 'http://portfolio.com/dsilva', 'disponible', 600.00, 'david.sound@gmail.com'),
	(4, 'Sofia', 'Torres', 'edicion', '12 años postproduccion', 'http://portfolio.com/storres', 'ocupado', 900.00, 'sofia.edit@gmail.com'),
	(5, 'Jorge', 'Ramirez', 'arte', '7 años en direccion de arte', 'http://portfolio.com/jramirez', 'disponible', 750.00, 'jorge.arte@gmail.com'),
	(6, 'Laura', 'Castro', 'fotografia', '4 años camara e iluminacion', 'http://portfolio.com/lcastro', 'disponible', 550.00, 'laura.cam@gmail.com'),
	(7, 'Felipe', 'Morales', 'sonido', '9 años en directos y microfonia', 'http://portfolio.com/fmorales', 'ocupado', 650.00, 'felipe.audio@gmail.com'),
	(8, 'Elena', 'Vargas', 'edicion', '6 años etalonaje y color', 'http://portfolio.com/evargas', 'disponible', 850.00, 'elena.color@gmail.com'),
	(9, 'Gabriel', 'Herrera', 'direccion', '15 años largometrajes', 'http://portfolio.com/gherrera', 'ocupado', 1500.00, 'gabriel.director@gmail.com'),
	(10, 'Patricia', 'Navarro', 'arte', '8 años vestuario y maquillaje', 'http://portfolio.com/pnavarro', 'disponible', 700.00, 'patricia.arte@gmail.com');

-- Volcando datos para la tabla imagenes_creativas.plan_rodaje: ~11 rows (aproximadamente)
INSERT INTO `plan_rodaje` (`cod_plan`, `cod_produccion`, `cod_localizacion`, `dia_rodaje`, `fecha`, `horario_inicio`, `horario_fin`, `escenas_programadas`, `personajes_requeridos`, `equipo_tecnico_asignado`, `equipamiento_necesario`, `requerimientos_especiales`, `plan_contingencia`) VALUES
	(1, 1, 1, 1, '2026-03-01', '08:00:00', '18:00:00', 'Escena 1', 'Andres Parra', 'Carlos Mendoza, David Silva', 'ARRI Alexa, Luces Aputure', 'Catering especial', 'Traslado a estudio 2 si llueve'),
	(2, 1, 2, 2, '2026-03-02', '18:00:00', '04:00:00', 'Escena 2', 'Christian Tappan', 'Laura Castro, Felipe Morales', 'RED Raptor, Grua Kupo', 'Camion pipa de agua', 'Camper con calefaccion'),
	(3, 2, 4, 1, '2026-03-05', '07:00:00', '15:00:00', 'Escena 3', 'Testimoniales', 'Ana Gomez, Sofia Torres', 'Sony FX6, Microfono Sennheiser', 'Permiso de transito', 'Usar toldos en lluvia'),
	(4, 3, 3, 1, '2026-03-10', '09:00:00', '17:00:00', 'Escena 4', 'Carolina Gaitan', 'Jorge Ramirez, Patricia Navarro', 'ARRI Alexa, SkyPanels', 'Piso antideslizante', 'Ninguno'),
	(5, 4, 8, 1, '2026-03-15', '19:00:00', '03:00:00', 'Escena 5', 'Julian Roman, Marlon Moreno', 'Gabriel Herrera, Elena Vargas', 'RED Raptor, Tubos Nanlite', 'Silenciador de planta', 'Uso de luces LED bateria'),
	(6, 4, 5, 2, '2026-03-16', '08:00:00', '18:00:00', 'Escena 6', 'Marlon Moreno', 'Carlos Mendoza, David Silva', 'ARRI Alexa, Maquina de humo', 'Seguridad privada', 'Edificio contiguo habilitado'),
	(7, 5, 10, 1, '2026-03-20', '16:00:00', '00:00:00', 'Escena 7', 'Flora Martinez', 'Lina Vega, Felipe Morales', 'Sony FX6, Ronin DJI', 'Consola de sonido en vivo', 'Generador auxiliar'),
	(8, 6, 3, 1, '2026-03-22', '08:00:00', '16:00:00', 'Escena 8', 'Margarita Rosa', 'Rodrigo Garcia, Jorge Ramirez', 'ARRI Alexa, Luces Fresnel', 'Filtros vintage', 'Planta electrica respaldo'),
	(9, 8, 2, 1, '2026-03-25', '20:00:00', '04:00:00', 'Escena 9', 'Natalia Reyes', 'Laura Castro, David Silva', 'RED Raptor, Proyector Vfx', 'Ambulancia en sitio', 'Refugio termico'),
	(10, 10, 9, 1, '2026-03-28', '06:00:00', '18:00:00', 'Escena 10', 'Manolo Cardona', 'Michael Bay Team', 'ARRI + RED, Drones 8K', 'Equipo de pirotecnia', 'Helicoptero medico rescate'),
	(11, 1, 1, 11, '2026-10-16', '08:00:00', '18:00:00', '1,2', 'Personaje principal, Personaje secundario', 'Carlos Mendoza, David Silva, Jorge Ramirez', 'ARRI Alexa, Luces Aputure, Micrófonos Sennheiser', 'Control de ruido externo', 'En caso de lluvia trasladar el rodaje a locación alternativa');

-- Volcando datos para la tabla imagenes_creativas.postproduccion: ~11 rows (aproximadamente)
INSERT INTO `postproduccion` (`cod_proceso`, `cod_produccion`, `tipo_proceso`, `responsable`, `fecha_inicio`, `fecha_fin_planificada`, `porcentaje_completado`, `material_utilizado`, `software`, `versiones_generadas`, `aprobaciones_necesarias`, `estado`) VALUES
	(1, 1, 'montaje', 'Sofia Torres', '2026-03-05', '2026-04-10', 45.00, 'Tomas opticas disco A y B', 'Adobe Premiere Pro', 'v1.0_Cut_Draft', 'Aprobacion Director', 'En Proceso'),
	(2, 2, 'etalonaje', 'Elena Vargas', '2026-03-08', '2026-03-25', 80.00, 'Material 4K NatGeo', 'DaVinci Resolve Studio', 'v2.1_ColorPassed', 'Aprobacion Productor', 'En Proceso'),
	(3, 3, 'sonorizacion', 'David Silva', '2026-03-12', '2026-03-18', 100.00, 'Audio_Toma6.wav', 'Pro Tools Ultimate', 'vFINAL_MIX_MASTER', 'Cliente Coca-Cola', 'Finalizado'),
	(4, 4, 'VFX', 'VFX Studios Med', '2026-03-20', '2026-05-30', 20.00, 'CGI Fondo Ciudad', 'Nuke / Maya', 'v0.1_Teaser_VFX', 'Director de Arte', 'En Proceso'),
	(5, 5, 'montaje', 'Sofia Torres', '2026-03-22', '2026-03-29', 90.00, 'Audio_Toma9.wav', 'Final Cut Pro', 'v1.0_SyncMusic', 'Universal Music', 'En Proceso'),
	(6, 6, 'etalonaje', 'Elena Vargas', '2025-09-01', '2025-10-15', 100.00, 'ProRes Drama', 'DaVinci Resolve', 'vMASTER_CINEMA_DCP', 'Productor Ejecutivo', 'Finalizado'),
	(7, 7, 'sonorizacion', 'Felipe Morales', '2026-03-02', '2026-03-06', 100.00, 'VoiceOver Nike', 'Pro Tools', 'vMASTER_TV_AUDIO', 'Cliente Nike', 'Finalizado'),
	(8, 8, 'VFX', 'Ghost VFX Lab', '2026-02-01', '2026-04-15', 35.00, 'Proyecciones Espectrales', 'Houdini / Blender', 'v0.3_Ectoplasma_Pass', 'Mike Flanagan', 'En Proceso'),
	(9, 9, 'montaje', 'Ana Gomez', '2025-06-01', '2025-07-30', 100.00, 'Material BBC Nature', 'Avid Media Composer', 'vMASTER_BBC_DOC', 'BBC London', 'Finalizado'),
	(10, 10, 'VFX', 'Industrial Light & Magic', '2026-03-29', '2026-06-30', 10.00, 'Explosion CGI 8K', 'Unreal Engine 5', 'v0.1_Previs_Explosion', 'Michael Bay', 'En Proceso'),
	(11, 1, 'Edición', 'Sofia Torres', '2026-10-20', '2026-11-10', 0.00, 'Material de rodaje principal', 'Adobe Premiere Pro', 'Versión 1.0', 'Director y productor ejecutivo', 'En Proceso');

-- Volcando datos para la tabla imagenes_creativas.produccion: ~11 rows (aproximadamente)
INSERT INTO `produccion` (`cod_produccion`, `titulo`, `tipo`, `genero`, `cliente_financiador`, `director`, `productor_ejecutivo`, `presupuesto_asignado`, `fecha_inicio`, `duracion_estimada`, `etapa_actual`, `estado`) VALUES
	(1, 'El Laberinto del Tiempo', 'pelicula', 'Ciencia Ficcion', 'Netflix', 'Guillermo del Toro', 'Alfonso Cuaron', 1200000.00, '2026-01-10', '120 min', 'preproduccion', 'En Proceso'),
	(2, 'Eco Urbano', 'documental', 'Medio Ambiente', 'NatGeo', 'Marina Silva', 'Carlos Restrepo', 250000.00, '2026-02-15', '60 min', 'postproduccion', 'En Proceso'),
	(3, 'Ritmo Sabor', 'comercial', 'Publicidad', 'Coca-Cola', 'Juan Gomez', 'Lucia Fernandez', 80000.00, '2026-03-01', '1 min', 'completado', 'Finalizado'),
	(4, 'Sombra Silenciosa', 'serie', 'Thriller', 'HBO Max', 'David Fincher', 'Jason Blum', 2500000.00, '2025-11-01', '8 episodios', 'postproduccion', 'En Proceso'),
	(5, 'Amanecer', 'videoclip', 'Musical', 'Universal Music', 'Lina Vega', 'Mateo Rios', 45000.00, '2026-03-10', '4 min', 'rodaje', 'En Proceso'),
	(6, 'Bajo la Lluvia', 'pelicula', 'Drama', 'Caracol Cine', 'Rodrigo Garcia', 'Cristina Echeverri', 600000.00, '2025-08-20', '95 min', 'distribucion', 'Finalizado'),
	(7, 'Fuerza Vital', 'comercial', 'Deportes', 'Nike', 'Esteban Lopez', 'Camila Osorio', 120000.00, '2026-02-28', '45 seg', 'completado', 'Finalizado'),
	(8, 'Cronicas Fantasmas', 'serie', 'Terror', 'Amazon Prime', 'Mike Flanagan', 'Trevor Macy', 1800000.00, '2026-01-05', '6 episodios', 'preproduccion', 'En Proceso'),
	(9, 'Mundo Profundo', 'documental', 'Naturaleza', 'BBC', 'David Attenborough', 'Alastair Fothergill', 950000.00, '2025-05-12', '90 min', 'distribucion', 'Finalizado'),
	(10, 'Vuelo Final', 'pelicula', 'Accion', 'Sony Pictures', 'Michael Bay', 'Jerry Bruckheimer', 3000000.00, '2026-02-01', '130 min', 'rodaje', 'En Proceso'),
	(11, 'Proyecto MediaPro Demo', 'Largometraje', 'Drama', 'Cliente Demo', 'Director Demo', 'Productor Demo', 500000000.00, '2026-10-15', '120', 'Preproduccion', 'En Proceso');

-- Volcando datos para la tabla imagenes_creativas.talento: ~11 rows (aproximadamente)
INSERT INTO `talento` (`cod_talento`, `nombres`, `apellidos`, `doc_identidad`, `fecha_nacimiento`, `representante`, `caracteristicas_fisicas`, `habilidades_especiales`, `trabajos_previos`, `disponibilidad`, `categoria_sindical`, `cache`, `ruta_fotografia`) VALUES
	(1, 'Andres', 'Parra', '1012345678', '1977-09-18', 'Agencia TALENTO S.A.', '1.78m, tez trigueña, ojos cafes', 'Acento paisa, artes marciales', 'El Patron del Mal', 'disponible', 'Actores Principales', 5000.00, NULL),
	(2, 'Natalia', 'Reyes', '1098765432', '1987-08-16', 'Latam Management', '1.65m, tez blanca, cabello castaño', 'Ingles fluido, danza contemporanea', 'Terminator Dark Fate', 'disponible', 'Actores Principales', 4500.00, NULL),
	(3, 'Margarita', 'Rosa', '1023456789', '1965-09-18', 'MAM Talent', '1.70m, tez blanca, rubia', 'Canto, equitacion', 'Cafe con aroma de mujer', 'ocupado', 'Primera Categoria', 6000.00, NULL),
	(4, 'Christian', 'Tappan', '1087654321', '1972-02-19', 'Agencia TALENTO S.A.', '1.80m, tez trigueña, con barba', 'Acento neutro, conduccion de riesgo', 'Distrito Salvaje', 'disponible', 'Actores Principales', 4000.00, NULL),
	(5, 'Carolina', 'Gaitan', '1034567890', '1984-05-16', 'Gaitan Management', '1.63m, tez trigueña, pelinegra', 'Canto profesional, doblaje', 'Encanto Disney', 'disponible', 'Primera Categoria', 3800.00, NULL),
	(6, 'Julian', 'Roman', '1076543210', '1977-11-23', 'Representaciones Art', '1.75m, tez trigueña, ojos oscuros', 'Manejo de armas utileria, imitación', 'Hasta que te conoci', 'ocupado', 'Actores Principales', 4200.00, NULL),
	(7, 'Paulina', 'Dávila', '1045678901', '1988-12-18', 'Talent Latino', '1.68m, tez blanca, cabello castaño', 'Ingles y Frances fluido', 'Luis Miguel La Serie', 'disponible', 'Primera Categoria', 3500.00, NULL),
	(8, 'Marlon', 'Moreno', '1065432109', '1966-05-18', 'Agencia Elite', '1.82m, tez trigueña, calvo', 'Artes marciales, boxeo', 'El Capo', 'disponible', 'Actores Principales', 5500.00, NULL),
	(9, 'Flora', 'Martinez', '1056789012', '1977-11-01', 'Flora Music & Film', '1.67m, tez trigueña, castaño', 'Canto Jazz, piano', 'Rosario Tijeras', 'disponible', 'Primera Categoria', 3900.00, NULL),
	(10, 'Manolo', 'Cardona', '1054321098', '1977-04-25', '11:11 Films', '1.85m, tez blanca, ojos claros', 'Direccion, deportes extremos', 'Who Killed Sara', 'ocupado', 'Actores Principales', 5800.00, NULL);

/*!40103 SET TIME_ZONE=IFNULL(@OLD_TIME_ZONE, 'system') */;
/*!40101 SET SQL_MODE=IFNULL(@OLD_SQL_MODE, '') */;
/*!40014 SET FOREIGN_KEY_CHECKS=IFNULL(@OLD_FOREIGN_KEY_CHECKS, 1) */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40111 SET SQL_NOTES=IFNULL(@OLD_SQL_NOTES, 1) */;
