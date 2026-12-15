# Análise de Notas

Script em Python que lê as notas de uma turma a partir de um CSV, calcula a média de cada aluno, define a situação (aprovado ou reprovado) e mostra as estatísticas gerais da turma em tabelas no terminal.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)

## O que o script faz

- Calcula a média das três notas de cada aluno
- Classifica como **Aprovado** (média ≥ 7) ou **Reprovado**
- Mostra o total de alunos, aprovados, reprovados e a média da turma
- Trata o erro de arquivo não encontrado

## Estrutura

```
analise-notas/
├── data/
│   └── notas_alunos.csv   # Nome, Nota1, Nota2, Nota3
├── src/
│   └── analise_notas.py
└── requirements.txt
```

## Como executar

```bash
pip install -r requirements.txt
python src/analise_notas.py
```

Execute a partir da raiz do projeto, para que o script encontre `data/notas_alunos.csv`.

## Autor

Guilherme Cristian · [LinkedIn](https://www.linkedin.com/in/guilherme-cristian01/) · [GitHub](https://github.com/GuilhermeCristia)
