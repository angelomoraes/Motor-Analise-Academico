class Aluno:
  def __init__(self, nome: str, media: float, frequencia: float) -> None:

    if len(nome.strip()) < 0:
      raise ValueError("O nome não pode ser vazio")
    if (0 > media > 10):
      raise ValueError("A média deve ser valor entre 0 e 10")
    if (0 > frequencia > 100):
      raise ValueError("A frequência deve ser valor entre 0 e 100")

    self.nome = nome
    self.media = media
    self.frequencia = frequencia

    def to_dict(self) -> dict:
      return{
        "nome": self.nome,
        "media": self.media,
        "frequencia": self.frequencia
      }