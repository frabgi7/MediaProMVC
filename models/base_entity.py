class BaseEntity:

    def __init__(self, identificador=None):
        self._identificador = identificador

    @property
    def identificador(self):
        return self._identificador

    def to_dict(self):
        raise NotImplementedError(
            "Cada entidad debe implementar su propio to_dict()."
        )

    def __str__(self):
        return f"Entidad ID: {self._identificador}"