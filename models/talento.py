
from models.base_entity import BaseEntity


class Talento(BaseEntity):

    def __init__(
        self,
        nombres,
        apellidos,
        doc_identidad,
        representante=None,
        disponibilidad=None,
        cache=0,
        ruta_fotografia=None
    ):
        super().__init__()

        self.nombres = nombres
        self.apellidos = apellidos
        self.doc_identidad = doc_identidad
        self._representante = representante
        self._disponibilidad = disponibilidad
        self.cache = cache
        self._ruta_fotografia = ruta_fotografia

    @property
    def nombres(self):
        return self._nombres

    @nombres.setter
    def nombres(self, valor):
        if not valor or not valor.strip():
            raise ValueError("Los nombres son obligatorios.")
        self._nombres = valor.strip()

    @property
    def apellidos(self):
        return self._apellidos

    @apellidos.setter
    def apellidos(self, valor):
        if not valor or not valor.strip():
            raise ValueError("Los apellidos son obligatorios.")
        self._apellidos = valor.strip()

    @property
    def doc_identidad(self):
        return self._doc_identidad

    @doc_identidad.setter
    def doc_identidad(self, valor):
        if not valor or not valor.strip():
            raise ValueError("El documento de identidad es obligatorio.")
        self._doc_identidad = valor.strip()

    @property
    def cache(self):
        return self._cache

    @cache.setter
    def cache(self, valor):
        if float(valor) < 0:
            raise ValueError("El caché no puede ser negativo.")
        self._cache = float(valor)

    def to_dict(self):
        return {
            "nombres": self._nombres,
            "apellidos": self._apellidos,
            "doc_identidad": self._doc_identidad,
            "representante": self._representante,
            "disponibilidad": self._disponibilidad,
            "cache": self._cache,
            "ruta_fotografia": self._ruta_fotografia
        }

    def __str__(self):
        return (
            f"{self._nombres} {self._apellidos} | "
            f"Documento: {self._doc_identidad}"
        )
