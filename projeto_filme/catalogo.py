import csv
from filme import Filme

class Catalogo:

    def __init__(self):
        self.filmes = []
        self.filme_atual = None
        self.visualizacoes = {}
        self.favoritos = []

    @staticmethod
    def _normalizar(texto):
        return texto.strip().lower()

    def verificar_duplicidade(self, filme):
        if not isinstance(filme, Filme):
            raise TypeError("É necessário informar um objeto da classe Filme")

        for cadastrado in self.filmes:
            if (self._normalizar(cadastrado.titulo) == self._normalizar(filme.titulo) and
                self._normalizar(cadastrado.diretor) == self._normalizar(filme.diretor) and
                self._normalizar(cadastrado.genero) == self._normalizar(filme.genero) and
                cadastrado.duracao == filme.duracao and
                cadastrado.ano == filme.ano):
                return True
        return False

    def adicionar_filme(self, filme):
        if not isinstance(filme, Filme):
            raise TypeError("É necessário informar um objeto da classe Filme")

        if self.verificar_duplicidade(filme):
            print(f"O filme {filme.titulo} já existe no catálogo. Cadastro não realizado.")
            return False

        self.filmes.append(filme)
        self.visualizacoes[filme] = 0
        print(f"O filme {filme.titulo} foi adicionado ao catálogo.")
        return True

    def remover_filme(self, filme):
        if filme not in self.filmes:
            print("Filme não encontrado no catálogo.")
            return False

        if self.filme_atual is filme:
            self.filme_atual = None

        self.visualizacoes.pop(filme, None)

        if filme in self.favoritos:
            self.favoritos.remove(filme)

        self.filmes.remove(filme)
        print(f"O filme {filme.titulo} foi removido do catálogo.")
        return True

    def assistir(self, filme):
        if filme not in self.filmes:
            print("O filme não está no catálogo.")
            return False

        if self.filme_atual is filme:
            print(f"O filme {filme.titulo} já está sendo assistido.")
            return False

        self.filme_atual = filme
        self.visualizacoes[filme] += 1
        print(f"Assistindo: {filme.titulo} de {filme.diretor}.")
        return True

    def pausar(self):
        if self.filme_atual is None:
            print("Nenhum filme está sendo assistido.")
            return False

        print(f"Pausando o filme {self.filme_atual.titulo}.")
        self.filme_atual = None
        return True

    def favoritar(self, filme):
        if filme not in self.filmes or filme in self.favoritos:
            return False
        self.favoritos.append(filme)
        print(f"O filme {filme.titulo} foi adicionado aos favoritos.")
        return True

    def desfavoritar(self, filme):
        if filme not in self.favoritos:
            return False
        self.favoritos.remove(filme)
        print(f"O filme {filme.titulo} foi removido dos favoritos.")
        return True

    def listar_filmes(self):
        if not self.filmes:
            print("Nenhum filme cadastrado no catálogo.")
            return
        for filme in self.filmes:
            print(filme)

    def filtrar_por_titulo(self, termo):
        termo = self._normalizar(termo)
        return [filme for filme in self.filmes if termo in self._normalizar(filme.titulo)]

    def filtrar_por_diretor(self, diretor):
        diretor = self._normalizar(diretor)
        return [filme for filme in self.filmes if diretor in self._normalizar(filme.diretor)]

    def filtrar_por_genero(self, genero):
        genero = self._normalizar(genero)
        return [filme for filme in self.filmes if genero in self._normalizar(filme.genero)]

    def filtrar_por_ano(self, ano):
        return [filme for filme in self.filmes if filme.ano == ano]

    def filtrar_por_duracao(self, min_minutos, max_minutos):
        return [filme for filme in self.filmes if min_minutos <= filme.duracao <= max_minutos]

    def exportar_csv(self, caminho):
        with open(caminho, "w", encoding="utf-8", newline="") as arquivo:
            escritor = csv.writer(arquivo)
            cabecalho = ["titulo", "diretor", "genero", "duracao", "ano", "visualizacoes", "favorito"]
            escritor.writerow(cabecalho)

            for filme in self.filmes:
                favorito = 1 if filme in self.favoritos else 0
                visualizacoes = self.visualizacoes[filme]
                dados = [
                    filme.titulo,
                    filme.diretor,
                    filme.genero,
                    filme.duracao,
                    filme.ano,
                    visualizacoes,
                    favorito
                ]
                escritor.writerow(dados)

        print(f"Catálogo exportado para {caminho}")

    def importar_csv(self, caminho):
        with open(caminho, "r", encoding="utf-8") as arquivo:
            leitor = csv.DictReader(arquivo)
            for linha in leitor:
                titulo = linha["titulo"]
                diretor = linha["diretor"]
                genero = linha["genero"]
                duracao = int(linha["duracao"])
                ano = int(linha["ano"])
                visualizacoes = int(linha["visualizacoes"])
                favorito = int(linha["favorito"])

                filme = Filme(titulo, diretor, genero, duracao, ano)
                adicionou = self.adicionar_filme(filme)

                if adicionou is not False:
                    self.visualizacoes[filme] = visualizacoes
                    if favorito == 1:
                        self.favoritos.append(filme)

        print("Importação concluída.")