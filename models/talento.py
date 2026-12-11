
from models.persona import Persona
from utils.exceptions import ErrorValidacion


class Talento(Persona):

    def __init__(
        self,
        nombres,
        apellidos,
        doc_identidad,
        representante=None,
        disponibilidad=None,
        cache=0,
        ruta_fotografia=None,
        identificador=None,
        fecha_nacimiento=None,
        caracteristicas_fisicas=None,
        habilidades_especiales=None,
        trabajos_previos=None,
        categoria_sindical=None
    ):
        super().__init__(nombres, apellidos, identificador)

        self.doc_identidad = doc_identidad
        self._fecha_nacimiento = fecha_nacimiento
        self._representante = representante
        self._caracteristicas_fisicas = caracteristicas_fisicas
        self._habilidades_especiales = habilidades_especiales
        self._trabajos_previos = trabajos_previos
        self._disponibilidad = disponibilidad
        self._categoria_sindical = categoria_sindical
        self.cache = cache
        self._ruta_fotografia = ruta_fotografia

    @property
    def doc_identidad(self):
        return self._doc_identidad

    @doc_identidad.setter
    def doc_identidad(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ErrorValidacion(
                "El documento de identidad es obligatorio."
            )

        if len(valor.strip()) > 20:
            raise ErrorValidacion(
                "El documento no puede superar 20 caracteres."
            )

        self._doc_identidad = valor.strip()

    @property
    def cache(self):
        return self._cache

    @cache.setter
    def cache(self, valor):
        try:
            valor = float(valor)
        except (ValueError, TypeError):
            raise ErrorValidacion("El caché debe ser numérico.")

        if valor < 0:
            raise ErrorValidacion("El caché no puede ser negativo.")

        self._cache = valor

    def to_dict(self):
        return {
            "nombres": self._nombres,
            "apellidos": self._apellidos,
            "doc_identidad": self._doc_identidad,
            "fecha_nacimiento": self._fecha_nacimiento,
            "representante": self._representante,
            "caracteristicas_fisicas": self._caracteristicas_fisicas,
            "habilidades_especiales": self._habilidades_especiales,
            "trabajos_previos": self._trabajos_previos,
            "disponibilidad": self._disponibilidad,
            "categoria_sindical": self._categoria_sindical,
            "cache": self._cache,
            "ruta_fotografia": self._ruta_fotografia
        }

    def __str__(self):
        return (
            f"{self._nombres} {self._apellidos} | "
            f"Documento: {self._doc_identidad}"
        )
