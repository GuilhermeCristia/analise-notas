import pandas as pd
from tabulate import tabulate

def analisar_notas():
    # Carrega os dados do arquivo CSV
    try:
        dados = pd.read_csv("data/notas_alunos.csv")
    except FileNotFoundError:
        print("Erro: Arquivo de dados não encontrado.")
        print("Certifique-se que o arquivo 'notas_alunos.csv' está na pasta 'data'")
        return

    # Calcula a média e situação de cada aluno
    dados['Média'] = dados[['Nota1', 'Nota2', 'Nota3']].mean(axis=1).round(2)
    dados['Situação'] = dados['Média'].apply(lambda x: 'Aprovado' if x >= 7 else 'Reprovado')

    # Estatísticas gerais
    total_alunos = len(dados)
    aprovados = sum(dados['Situação'] == 'Aprovado') 
    reprovados = total_alunos - aprovados
    media_turma = dados['Média'].mean().round(2)

    # Exibe os resultados
    print("\n" + "="*60)
    print("ANÁLISE DE NOTAS DOS ALUNOS".center(60))
    print("="*60 + "\n")
    
    print(tabulate(dados, headers='keys', tablefmt='grid', showindex=False))
    
    print("\n" + "-"*60)
    print(f"Total de Alunos: {total_alunos}")
    print(f"Aprovados: {aprovados} ({aprovados/total_alunos:.1%})")
    print(f"Reprovados: {reprovados} ({reprovados/total_alunos:.1%})")
    print(f"Média da Turma: {media_turma}")
    print("-"*60 + "\n")

if __name__ == "__main__":
    analisar_notas()