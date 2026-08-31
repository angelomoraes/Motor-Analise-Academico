# MOTOR DE ANALISE ACADÊMICA

## OBJETIVO
Este programa visa analisar, por meio de cálculos, o risco de evasão acadêmica de alunos. Ele recebe via terminal o nome, a média final e o percentual de frequência do aluno, validando os dados em tempo real. 
O sistema classifica a situação do aluno com base nas seguintes regras de negócio:
- **Risco Alto:** Média menor que 6 E frequência menor que 75.
- **Risco Moderado:** Apenas uma das condições acima for verdadeira.
- **Risco Baixo:** Média igual ou superior a 6 E frequência igual ou superior a 75.

## ESTRUTURA DE CLASSES (POO)
Uma Programação Orientada a Obejtos garante encapsulamento e responsabilidade única:
-  **`Aluno`:** Classe responsável por armazenar os atributos individuais (nome, média e frequência). Também realiza a validação nativa para impedir notas fora do padrão e possui um método `to_dict()` para exportação.
-   **`Turma`:** Atua como o repositório de dados. Gerencia a lista de objetos `Aluno`, calcula a média geral, busca estudantes pelo nome e gera relatórios textuais da classe.
-   **`MotorAnalise`:** O motor central de lógica de negócios. Avalia os dados do aluno e calcula o risco de abandono, gerando a string final de diagnóstico.
-   **`main` (Script Principal):** Atua como o ponto de entrada e controlador da aplicação. É responsável por interagir com o usuário via terminal, capturar os inputs, instanciar os objetos e orquestrar a comunicação entre as classes `Turma`, `Aluno` e `MotorAnalise`.

## Como Executar
1. Tenha o Python 3 instalado na sua máquina.
2. Baixe o arquivo e extraia o pacote ZIP para uma pasta de sua preferência.
3. Abra o terminal (ou prompt de comando/PowerShell).
4. Navegue até o diretório onde o arquivo foi salvo.
5. Digite o seguinte comando e aperte Enter:
   ```
   python main.py
   ```

## EXEMPLO DE SAÍDA
```
Universidade: Unisanta

Nome: Angelo
Média (0-10): 8
Frequência (0-100): 80

Deseja cadastrar outro aluno? (S/N): s

Nome: Mirella
Média (0-10):   
Digite apenas números válidos!

Nome: Mirella
Média (0-10): 9
Frequência (0-100): 90

Deseja cadastrar outro aluno? (S/N): s

Nome: Vladzoka
Média (0-10): 10
Frequência (0-100): 100

Deseja cadastrar outro aluno? (S/N): n
===  Unisanta  ===
NOME            |  MÉDIA  |  FREQUÊNCIA  |   RISCO   
Angelo          |   8.0   |     80.0     |   baixo   
Mirella         |   9.0   |     90.0     |   baixo   
Vladzoka        |  10.0   |    100.0     |   baixo   

--- Análise de risco acadêmico ---
Média geral da turma: 9.00
Menor frequência: 80.0
Total de alunos: 3

Deseja pesquisar o relatório de um aluno? (S/N): s
Digite o nome do aluno a ser pesquisado: Vladzoka
Vladzoka        |  10.0   |    100.0     |   baixo 
```