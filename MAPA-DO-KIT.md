# Mapa do kit

Uma linha por peça: o que é, por que está aqui e o que você troca quando montar a pasta do seu escritório. A ordem da última coluna é a ordem sugerida para a troca.

## O escritório

| Peça | O que é | Por que está aqui | Para o seu escritório |
|---|---|---|---|
| `CLAUDE.md` | O orquestrador: importa o `AGENTS.md` e diz o que é do Claude Code | O Claude lê no começo de toda conversa | Mantenha. Ajuste só se mudar o jeito de delegar |
| `AGENTS.md` | O manual da pasta, para qualquer IA | Outras IAs leem este nome, e não o `CLAUDE.md` | 1º: mantenha a estrutura e troque "Quem somos" |
| `fundacao/escritorio.md` | Quem é o escritório | Nasce na aula, pelo grill | 2º: refaça o grill com as suas respostas |
| `fundacao/regras.md` | O que a IA faz sozinha e o que espera visto | Nasce na aula, pelo grill | 3º: refaça o grill com as suas respostas |
| `fundacao/honorarios.md` | A política de preço | A skill de proposta faz conta com as tabelas | 4º: troque pelos seus valores e regras |
| `fundacao/identidade-visual.md` | Cores, fontes e estrutura dos documentos | O gerador de Word lê daqui | 5º: troque pelas suas cores e fontes |
| `fundacao/redacao.md` | O padrão de escrita | A IA escreve como a casa | Reescreva com exemplos seus |
| `fundacao/posicoes.md` | Teses que a casa adota e rejeita | A IA avisa quando um pedido contraria | Escreva as suas |
| `fundacao/nomenclatura.md` | A regra de nomes dos documentos que chegam, com os tipos e os códigos | A skill de entrada nomeia por ela, e o script confere | Ajuste a tabela de tipos aos documentos que você recebe |
| `fundacao/decisoes.md` | Decisões com motivo, custo e o que as reabre | É a resposta a "por que fazemos assim?" | Comece com três decisões reais |
| `conhecimento/playbooks/` | Como fazer a proposta de consultivo e de contencioso | A skill segue o playbook | Troque pelos passos do seu escritório |
| `conhecimento/modelos/` | Fichas de cliente e de caso, ata | Toda página sai no mesmo formato | Mantenha |
| `clientes/` | Clientes e casos fictícios | Material da aula | Apague e comece pelos seus, um cliente por vez |
| `pendencias.md` | O que espera o advogado | A IA nunca dá baixa sozinha | Mantenha, vazio |
| `.claude/settings.json` | Configuração da pasta: memória automática desligada | A pasta é a única memória | Mantenha |

## Os procedimentos (skills)

| Skill | O que faz | Para o seu escritório |
|---|---|---|
| `verificar-ambiente` | Confere se o computador está pronto | Mantenha |
| `grill-escritorio` | Entrevista e escreve o `escritorio.md` | Use com as suas respostas |
| `grill-regras` | Entrevista e escreve o `regras.md` | Use com as suas respostas |
| `processar-entrada` | Lê o que chegou em `entrada/`, nomeia pela regra da casa, arquiva no caso e atualiza as fichas; o script confere os nomes | Mantenha; ela segue a sua `nomenclatura.md` |
| `reuniao-cliente` | Da transcrição à ata, às pendências e às fichas | Ajuste o modelo de ata |
| `proposta-honorarios` | Da transcrição à proposta em Word | Funciona com os seus playbooks e a sua política |
| `documento-padrao` | Gera o Word no padrão visual | Funciona com a sua identidade visual |

Mais peças entram na parte 2 da imersão: ingestão de documento grande, subagentes, conectores na pasta, rotinas e controle.
