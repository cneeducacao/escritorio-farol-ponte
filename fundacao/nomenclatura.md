# Como nomeamos os documentos

- Origem: advogado
- Fonte: decisão da casa
- Conferido em: 12/12/2026
- Status: vigente

Todo documento que chega de fora (do cliente, da outra parte, do tribunal, do contador) é guardado em `documentos/` do caso com um nome que diz, sem abrir o arquivo, **de quem é, o que é, de quando é e em que estado está**. Quem renomeia é a skill `processar-entrada`; o script `conferir_nomes.py`, dentro dela, confere se todos os nomes seguem esta regra.

## O nome

```
NN__ENT__TIPO__QUALIFICADOR__descricao[__STATUS].ext
```

Exemplos:

```
01__RNL__TRANSC__2026-12-10__primeiro-atendimento.md
02__MSC__CS__ALT-05__contrato-social-consolidado.md
04__EMS__BAL__2025__balanco-resumido.pdf
10__LCF__MINUTA__2026-12-09__linhas-de-defesa-estagiario__RASC.md
```

Regras de escrita: sem acento, sem cedilha, sem espaço. Entre os campos, **dois sublinhados** (`__`); dentro de um campo, hífen. A extensão é a do arquivo original (`.pdf`, `.docx`, `.md`).

## Os campos

**1. NN, a ordem de chegada no caso.** Dois dígitos, continuando a numeração que já existe na pasta (`01`, `02`... `11`). É o número que se usa para citar: "doc. 05". Nunca se renumera.

**2. ENT, a sociedade.** O código de três letras da sociedade a que o documento pertence. Cada sociedade do cliente recebe um código, registrado na ficha do cliente (`cliente.md`), inclusive o cliente que tem uma empresa só: o custo de atribuir é uma linha; o de não atribuir aparece no dia em que o cliente abre a segunda empresa. O código nunca muda, mesmo que a razão social mude. `GRP` é reservado ao documento que trata do grupo ou da família inteira, e não de uma sociedade. Em e-mail e mensagem, vale a sociedade de quem escreve ou de quem é o assunto; `GRP`, se vier dos sócios em conjunto ou tratar de todas as sociedades.

**3. TIPO, o que o documento é.** Um código da tabela abaixo. Se nenhum servir, o documento **não** é forçado num tipo: fica em `entrada/` e vira pendência para o advogado decidir.

| Código | Documento |
|---|---|
| `TRANSC` | Transcrição de reunião |
| `ATA` | Ata de reunião ou assembleia |
| `CS` | Contrato social e suas alterações |
| `EST` | Estatuto social |
| `ACS` | Acordo de sócios ou de acionistas |
| `BAL` | Balanço e demonstrações contábeis |
| `CERT` | Certidão |
| `AINF` | Auto de infração |
| `NOTIF` | Notificação (extrajudicial ou fiscal) |
| `AR` | Aviso de recebimento |
| `NF` | Nota fiscal |
| `COMP` | Comprovante (pagamento, entrega, protocolo) |
| `GUIA` | Guia de recolhimento |
| `CTR` | Contrato com terceiro (locação, fornecimento, prestação de serviço) |
| `PROC` | Procuração |
| `CARTA` | Carta, inclusive carta de intenções |
| `PROP` | Proposta ou termos de terceiro (termos indicativos, oferta) |
| `MEM` | Memorando, parecer ou relatório de terceiro (contador, auditor, perito) |
| `INDICE` | Índice de sala de dados ou de acervo |
| `EMAIL` | E-mail ou troca de e-mails |
| `MSG` | Mensagens de aplicativo |
| `BO` | Boletim de ocorrência |
| `PET` | Petição (inclusive a da outra parte) |
| `DEC` | Decisão, despacho ou sentença |
| `CIT` | Mandado e certidão de citação ou de intimação |
| `MAT` | Matrícula de imóvel |
| `MINUTA` | Minuta ou rascunho produzido pelo escritório e guardado como documento do caso |

**4. QUALIFICADOR, o que distingue o documento dentro do tipo.** Uma de quatro formas, e só estas:

| Forma | Quando | Exemplo |
|---|---|---|
| Data completa | O documento tem uma data que importa (a regra geral) | `2026-12-10` |
| Ano | Documento de exercício (balanço, demonstrações) | `2025` |
| Sequência | Documento numerado em série (alterações de contrato social) | `ALT-05` |
| `SD` | Sem data conhecida | `SD` |

A sequência usa sempre dois dígitos, para `ALT-02` vir antes de `ALT-10`. Documento sem data não fica sem nome: recebe `SD`.

**5. Descrição.** Minúsculas, palavras separadas por hífen, em termos que qualquer pessoa da equipe reconheça: `primeiro-atendimento`, `contrato-social-consolidado`, `resposta-a-notificacao`.

**6. STATUS, só quando o documento não é definitivo.** Sem status, o documento é definitivo e vigente.

| Código | Quer dizer |
|---|---|
| `RASC` | Rascunho, não revisado |
| `REV` | Em revisão |
| `PRE-ASSINATURA` | Pronto, esperando assinatura |
| `ASSINADO` | Assinado por todas as partes |
| `PROTOCOLADA` | Peça protocolada |
| `DUP` | Cópia de um documento que já está na pasta |

## O que não se encaixa

- **Duplicata:** não se apaga. Recebe o mesmo nome do original, com `__DUP` no fim, e vai para `documentos/duplicatas/` do caso. Não ganha número novo: o número mostra de qual documento é cópia. O original fica no lugar, com o nome limpo.
- **Sem tipo, sem caso ou ilegível:** fica em `entrada/`, e entra uma linha em `pendencias.md` dizendo o que falta decidir. Nada fica solto, e nada é forçado num tipo errado.

## O que esta regra não cobre

O que o escritório **produz** para o cliente vai em `trabalho/` do caso, com a data no começo do nome (`2026-12-14-proposta-de-honorarios.docx`), como diz o `AGENTS.md`. Esta regra é para o que **chega**.
