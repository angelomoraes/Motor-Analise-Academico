from alunos import Aluno

class MotorAnalise:
    def __init__(self,nome_instituicao : str) -> None:    
      self.nome_instituicao = nome_instituicao

    def calcular_risco(self, aluno: Aluno) -> str:
      if aluno.media < 6  and aluno.frequencia < 75:
          return "alto"
      elif aluno.media < 6 or aluno.frequencia < 75:
          return "moderado"
      return "baixo"

    def analisar_aluno(self, aluno: Aluno) -> float:
        return self.calcular_risco(aluno)

    def mensagem_diagnostico(self, aluno: Aluno) -> str:
        return (f"{aluno.nome:<15} | {aluno.media:^7} | {aluno.frequencia:^12} | {self.analisar_aluno(aluno):^10}")