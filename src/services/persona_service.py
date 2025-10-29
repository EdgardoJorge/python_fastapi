class PersonaService:
    
    listaPersona:list = [
        {'nombre': 'pepito', 'edad': 20}
    ] 

    @classmethod
    def obtenerPersonas(cls):
        return cls.listaPersona
        