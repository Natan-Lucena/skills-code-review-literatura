# Pacote de replicação: Skills de revisão de código à luz da literatura

Material do artigo "Uma Revisão de Skills de Revisão de Código para Agentes de IA em Comparação com a Literatura de Revisão de Código".

## Conteúdo

| Caminho | Descrição |
|---|---|
| `selecao/indicadores-repositorios.csv` | Fontes avaliadas, indicadores (estrelas, contribuidores, último commit, coletados em 2026-11-16), commit copiado e resultado dos critérios |
| `selecao/skills-candidatas.csv` | As 13 skills selecionadas e o número de palavras de cada uma |
| `dados/matriz_skill_categoria.csv` | Matriz skill x 13 categorias de defeito (1 = coberta), com cobertura |
| `dados/matriz_skill_pratica.csv` | Matriz skill x 10 práticas de redação (1 = presente), com aderência |
| `dados/evidencias.csv` | Trecho da instrução que justifica cada enquadramento e instruções sem respaldo |
| `dados/resumo.json` | Indicadores agregados citados no artigo |
| `scripts/dados.py` | Script (Python 3.10+, só biblioteca padrão) que gera os arquivos de `dados/` a partir do enquadramento |

Para reproduzir: `python3 scripts/dados.py` (os arquivos são gravados na pasta do script).

## Instrumento

Categorias de defeito: Recurso, Verificação, Interface, Lógica, Temporização, Suporte, Defeitos amplos (funcionais); Documentação, Representação visual, Estrutura (evolutibilidade), segundo Mäntylä e Lassenius (2009); Segurança, Desempenho e Testes (complementares).

Práticas: P1 pedir ação concreta; P2 explicar o motivo; P3 propor a solução; P4 evitar perguntas de esclarecimento e elogios; P5 indicar severidade e priorizar; P6 citar a boa prática; P7 evitar falsos positivos e comentários supérfluos; P8 compreender o propósito da alteração; P9 restringir os comentários à alteração; P10 sinalizar alterações extensas e sugerir divisão.

Regras: instrução é cada frase ou item de lista que orienta o agente a verificar algo ou a redigir o comentário de certa forma; uma categoria é coberta quando ao menos uma instrução a orienta explicitamente (menções incidentais ou exclusões explícitas não contam); instruções sem enquadramento são registradas como "sem respaldo".

## Procedência

As skills pertencem a seus autores e podem ser obtidas nos repositórios de origem, nos commits indicados em `selecao/indicadores-repositorios.csv`. Os trechos em `dados/evidencias.csv` são citações curtas para fins de análise acadêmica.
