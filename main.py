from alunos import Aluno
from motor_analise import MotorAnalise
from turma import Turma

def main() -> None:
  universidade = input("Universidade: ")
  motor = MotorAnalise(universidade)
  turma = Turma()

  while True:
    try:
      nome = input("\nNome: ")
      media = float(input("Média (0-10): "))
      frequencia = float(input("Frequência (0-100): "))
      turma.adicionar_aluno(Aluno(nome, media, frequencia))
    except ValueError:
      print("Digite apenas números válidos!")
      continue

    continuar = input("\nDeseja cadastrar outro aluno? (S/N): ").strip().upper()
    if continuar != 'S':
      break
  
  print("=== ", universidade, " ===")

  print(f"{'NOME':^15} | {'MÉDIA':^7} | {'FREQUÊNCIA':^12} | {'RISCO':^10}")
  for aluno in turma.lista_alunos:
    print(motor.mensagem_diagnostico(aluno))

  print(turma.resumo_textual())

  while True:
    pesquisa = input("\nDeseja pesquisar o relatório de um aluno? (S/N): ").strip().upper()
    if pesquisa != 'S':
      break
    nome_digitado = input("Digite o nome do aluno a ser pesquisado: ")
    aluno_encontrado = turma.buscar_nome(nome_digitado)

    if aluno_encontrado:
      print(motor.mensagem_diagnostico(aluno_encontrado))
    else:
      print("Aluno não encontrado")

if __name__ == "__main__":
  main()