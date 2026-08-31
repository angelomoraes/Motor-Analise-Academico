from alunos import Aluno

class Turma:
    def __init__(self) -> None:
        self.lista_alunos = []
    
    def calcular_media(self) -> float:
        if not self.lista_alunos: return 0.0
        soma = sum(aluno.media for aluno in self.lista_alunos)
        return soma / len(self.lista_alunos)

    def menor_frequencia(self) -> str:
        if not self.lista_alunos: return 0.0

        return min(aluno.frequencia for aluno in self.lista_alunos)

    def buscar_nome(self, nome: str) -> Aluno | None:
        for aluno in self.lista_alunos:
            if nome.lower() == aluno.nome.lower():
                return aluno
        return None

    def resumo_textual(self) -> str:
        media_geral = self.calcular_media()
        menor_freq = self.menor_frequencia()
        total = len(self.lista_alunos)

        return(f"\n--- Análise de risco acadêmico ---\nMédia geral da turma: {media_geral:.2f}\nMenor frequência: {menor_freq}\nTotal de alunos: {total}")

    def adicionar_aluno(self, aluno: Aluno) -> None:
        self.lista_alunos.append(aluno)
