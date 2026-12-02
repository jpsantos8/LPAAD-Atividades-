class Filme:

    def __init__(self, titulo, diretor, genero, duracao, ano):
        
        self._titulo = self._validar_string(titulo, "titulo")
        self._diretor = self._validar_string(diretor, "diretor")
        self._genero = self._validar_string(genero, "genero")
        self._duracao = self._validar_int(duracao, "duracao")  
        self._ano = self._validar_int(ano, "ano")

        
        self._favorito = False
        self._visualizacoes = 0

    # ---------- Validação ----------
    @staticmethod
    def _validar_string(valor, atributo):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError(f"o atributo {atributo} deve ser um texto não vazio.")
        return valor.strip()

    @staticmethod
    def _validar_int(valor, atributo):
        if type(valor) is not int or valor <= 0:
            raise ValueError(f"o atributo {atributo} deve ser um número inteiro positivo.")
        if atributo == "ano" and valor < 1888:
            raise ValueError("o atributo ano deve ser maior ou igual a 1888.")
        return valor

    

    # ---------- Propriedades de leitura ----------
    @property
    def titulo(self): 
        return self._titulo
    
    @property
    def diretor(self): 
        return self._diretor
    
    @property
    def genero(self): 
        return self._genero
    
    @property
    def duracao(self): 
        return self._duracao
    
    @property
    def ano(self): 
        return self._ano
    
    @property
    def favorito(self): 
        return self._favorito
    
    @property
    def visualizacoes(self): 
        return self._visualizacoes

    # ---------- Representação textual ----------

    def __str__(self):
        horas = self.duracao // 60
        minutos = self.duracao % 60
        return f"{self._titulo} - {self._diretor} ({self._genero}) - {horas:02d}:{minutos:02d} assistido {self.visualizacoes}"

        # ---------- Funcionalidade adicional ----------
    def favoritar(self):
        if self._favorito:
            return False
        self._favorito = True
        return True

    def desfavoritar(self):
        if not self._favorito:
            return False
        self._favorito = False
        return True

    def assistir(self):
        self._visualizacoes += 1
        return self._visualizacoes

    def _restaurar_estado(self, visualizacoes, favorito):
        """Usado na importação do CSV para recuperar os dados adicionais."""
        self._visualizacoes = max(0, int(visualizacoes))
        self._favorito = bool(favorito)