# Parte 1: a base e o motor

> Domingo, 13/12/2026, das 9h às 13h05, intervalo às 11h11. Antes das 9h: leia "Comece por aqui" e faça a instalação. Durante a aula: deixe este guia aberto ao lado do app do Claude e copie os pedidos com o botão **Copiar**. Para aprofundar, o [ebook](https://imersao-ia-advogados.vercel.app/ebook/).

## Comece por aqui

### Como usar este guia · leia antes da aula

Hoje você monta, na sua máquina, o sistema de um escritório que trabalha com IA: uma pasta com o que o escritório sabe, as regras, os procedimentos e as conexões. Você faz isso num escritório **fictício** (o starter kit) e, depois da imersão, repete no seu.

Você não digita comandos: cola pedidos no Claude e aprova o que ele propõe. Cada passo deste guia tem:

| Marca | O que é |
|---|---|
| **No Claude Code** | O pedido a colar, numa caixa com o botão **Copiar** |
| **Confira** | O que deve aparecer na sua tela |
| **Poste no chat** | Uma resposta de uma linha, no chat da transmissão |
| **Se travou** | A saída. No fim de cada bloco há um pedido que traz o resultado pronto |

### Antes das 9h: instalação e contas · passo a passo

São seis passos, cerca de 30 minutos.

1. **App do Claude.** Baixe em **claude.com/download** e entre com a sua conta. Precisa de **plano pago** (o gratuito não abre a aba Code). Recomendamos o **Max** nos dias de aula.
2. **Python** (gera os documentos em Word). **Windows:** baixe em **python.org/downloads** e, **na primeira tela do instalador, marque "Add python.exe to PATH"**. **Mac:** o passo 6 confere.
3. **Git** (baixa o kit e guarda o histórico da pasta). **Windows:** baixe em **git-scm.com** e instale com as opções marcadas. **Mac:** o passo 6 confere; se faltar, aceite a instalação que o sistema oferecer.
4. **Conta no GitHub,** em **github.com** (gratuita). Hoje é opcional; no sábado você guarda o seu escritório lá.
5. **Conta no Jusratio,** em **jusratio.com.br** (plano gratuito, sem cartão). É o conector de jurisprudência, usado por volta do meio-dia.
6. **O teste.** Crie uma pasta vazia chamada `teste-imersao` (fora do OneDrive, iCloud, Dropbox ou Google Drive). Abra o app, clique na aba **Code**, escolha essa pasta e cole:

**No Claude Code:**

```
Verifique se o Python 3.9 ou mais novo e o Git estão instalados neste computador e me diga as versões. Se faltar algum, me explique como instalar, passo a passo, para alguém que não programa. Não rode nenhum comando de instalação sem me perguntar antes.
```

**Confira:** ele responde as versões do Python e do Git. Se pedir permissão para olhar o computador, aprove.

| Pronto? | |
|---|---|
| App do Claude com plano pago, aba Code abrindo | ☐ |
| Python (no Windows, com o PATH marcado) | ☐ |
| Git | ☐ |
| Conta no GitHub | ☐ |
| Conta no Jusratio, com login funcionando | ☐ |
| O teste respondeu as versões | ☐ |

### O dia, num quadro só · índice

| Hora | O que você faz |
|---|---|
| 9:00 | Baixa o kit e assiste a uma demonstração |
| 9:29 | A teoria, em 16 minutos |
| 9:45 | Conhece a pasta e o kit |
| 10:00 | **Constrói a base:** a cronologia de um caso, a entrevista sobre o escritório, as fichas, um e-mail que chega, os testes |
| 11:11 | Intervalo |
| 11:31 | **As regras:** a entrevista do que exige o seu visto, os modos de permissão, a trava da fundação |
| 12:02 | **O conector:** liga o Jusratio e confere as citações de um rascunho |
| 12:29 | **A primeira skill:** transforma a cronologia num procedimento e faz uma ata |
| 12:55 | Fechamento |

**Sábado, 19/12:** documento grande, ajudantes em paralelo, e-mail e agenda, a proposta completa, o controle e as rotinas, e a passagem para o seu escritório. **Partes 3 e 4 (a definir):** busca em bases enormes e sistemas na nuvem.

### A ideia da imersão, em resumo · leitura de 5 minutos

- **O problema não é a inteligência do modelo; é a falta de estrutura em volta dele.** O próximo salto não está no prompt; está na arquitetura.
- **O modelo (LLM)** escreve o texto mais provável. Não sabe a lei vigente numa data, como os tribunais a leem, nem os documentos do seu caso. Quando falta, ele completa com o que soa certo: a **alucinação**. Uma petição bem escrita não é uma petição correta.
- **A mesa (janela de contexto)** tem borda. Mesa cheia é mais cara e pior. Por isso: uma sessão por tarefa, e o que vale sempre fica num arquivo.
- **A solução é um harness:** tudo o que fica em volta do modelo. Aqui ele tem a forma de um **prédio**: o modelo é o motor, no subsolo; seis andares (base, regras, procedimentos, acessos, rotinas, controle); três colunas (contexto, orquestração, evolução); você no telhado. O prédio inteiro é o **Agentic OS**.
- **As palavras-chave:** **skill** é o manual de uma tarefa, que o Claude usa sozinho; **script** é um programa dentro da skill, para o que sai igual sempre; **conector (MCP)** liga a IA a um sistema de fora; **guardrail** é qualquer trava (a regra pede, a permissão pergunta ou proíbe, o hook confere). O glossário está no fim deste guia.

### O starter kit · leitura de 3 minutos

É a pasta que você baixa às 9h: o escritório **fictício** Farol & Ponte Advogados, já montado na arquitetura da imersão, com quatro casos, sete skills prontas e a pasta `aula/` (este guia, as respostas das entrevistas, os arquivos de retomada). Todos começam da mesma pasta, ninguém expõe cliente de verdade, e dá para errar à vontade.

**Depois da imersão, ele vira o seu escritório.** Você baixa de novo numa pasta nova e troca o fictício pelo real, na ordem do `MAPA-DO-KIT.md`: o "Quem somos" do `AGENTS.md`; as duas entrevistas com as suas respostas; a política de honorários; a identidade visual; a redação, as posições, as decisões e a regra de nomes; e os seus clientes, um por vez.

### M00 · Os quatro casos · antes das 9h

A turma vota em dois casos (um de cada grupo) e todos trabalham nesses dois.

| Grupo | Caso | Pasta |
|---|---|---|
| Contencioso | 1. Rota Norte Logística: cobrada em R$ 380 mil por pneus; a defesa é o lote com defeito devolvido | `clientes/rota-norte-logistica/2026-12-acao-de-cobranca` |
| Contencioso | 2. Laticínios Campo Firme: o sócio de 30% quer sair; dissolução parcial | `clientes/campo-firme-laticinios/2026-12-dissolucao-parcial` |
| Extrajudicial | 3. Moinho Serra Clara: acordo de sócios e holding antes da entrada de um fundo | `clientes/moinho-serra-clara/2026-12-acordo-de-socios` |
| Extrajudicial | 4. Agrovale Distribuidora: due diligence antes de comprar a Embalagens Serrana | `clientes/agrovale-distribuidora/2026-12-due-diligence-embalagens-serrana` |

**Nos pedidos:** troque `<caso do contencioso>` e `<caso extrajudicial>` pela pasta inteira do caso votado (coluna da direita), e `<cliente>` pelo nome que vem logo depois de `clientes/` (por exemplo, `rota-norte-logistica`).

## Entender, em uma hora

### M01 · Boas-vindas · 9:00

O instrutor apresenta o dia. **Poste no chat:** de onde você fala e sua área.

### M02 · Baixar o kit · 9:04

O **git** guarda o histórico da pasta; o **GitHub** é o site onde o kit está publicado. Você não digita o comando: pede, o Claude mostra, você aprova.

1. Na aba **Code**, abra a pasta `teste-imersao` e cole:

**No Claude Code:**

```
Baixe com o git o repositório https://github.com/cneeducacao/escritorio-farol-ponte para uma pasta chamada Imersao, dentro da minha pasta de usuário (fora da Área de Trabalho, de Documentos e de qualquer pasta sincronizada com OneDrive, iCloud, Dropbox ou Google Drive). A pasta do kit deve ficar em Imersao/escritorio-farol-ponte. Se o git não estiver instalado, me explique como instalar e pare. No fim, me diga o caminho completo da pasta.
```

2. Leia o comando que ele mostrar e **aprove**.
3. Na aba Code, abra a pasta `escritorio-farol-ponte` (dentro de `Imersao`). **É nela que você trabalha o dia todo.** Cole:

**No Claude Code:**

```
Verifique meu ambiente.
```

**Confira:** uma tabela com tudo "ok". **Poste no chat:** "pronto", ou o erro. **Se travou:** abra github.com/cneeducacao/escritorio-farol-ponte, clique em **Code**, depois **Download ZIP**, e descompacte em `Imersao`.

### M03 · Demonstração: a proposta, três vezes · 9:16

Só assista. O instrutor faz o mesmo pedido três vezes: no Chat, na pasta sem procedimento, e na pasta com uma skill. Repare de onde vem o valor em cada rodada. **Poste no chat:** qual das três você usa hoje (1, 2 ou 3).

### M04 · Votação · 9:26

**Poste no chat:** o número do contencioso e o do extrajudicial (por exemplo, "1 e 3"). Os caminhos dos casos estão no M00.

### M05 · O problema, a solução e as palavras · 9:29

Só assista: é o resumo da leitura "A ideia da imersão". **Poste no chat:** qual falha você já viveu (citação inventada, resposta genérica, conhecimento perdido, documento colado inteiro).

### M10 · A pasta e o kit · 9:45

A pasta tem cinco gavetas, e cada informação mora num lugar só:

| Gaveta | O que guarda |
|---|---|
| `fundacao` | Quem somos, regras, preço, redação, posições, decisões, regra de nomes. Só muda quando você pede |
| `conhecimento` | Playbooks e modelos (as fichas, a ata) |
| `clientes` | Uma pasta por cliente; dentro, uma por caso, com `documentos/` (o que chegou), `fundamentacao/` (lei conferida) e `trabalho/` (o que a IA produz) |
| `entrada` | O que chegou e ainda não foi arquivado |
| `rotinas` | As rotinas (sábado) |

Na raiz: `CLAUDE.md` e `AGENTS.md` (as instruções), `pendencias.md` (o que espera por você) e `MAPA-DO-KIT.md`. A pasta `.claude`, oculta, guarda as skills: no Finder, **Cmd + Shift + ponto** mostra.

**Faça:** abra a pasta, ache as cinco gavetas e o `pendencias.md`; abra o `MAPA-DO-KIT.md` e a pasta `aula/`. **Poste no chat:** quantos arquivos há em `fundacao`.

## Construir: a tela e o primeiro trabalho

### M11 · A tela e a primeira aprovação · 10:00

Antes de editar ou rodar um comando, o Claude pergunta. **Verde:** ler e procurar (nem pergunta). **Amarelo:** editar dentro da pasta (leia a diferença e aprove). **Vermelho:** fora da pasta, apagar, instalar, enviar (pare e leia). Recusar não quebra nada.

1. No seletor junto da caixa de pedido, escolha o modo **Manual** e cole:

**No Claude Code:**

```
Acrescente uma linha em pendencias.md, com a data de hoje, dizendo "conferir o ambiente com o instrutor".
```

2. Aprove e abra a diferença (vermelho saiu, verde entrou).
3. Troque o modo para **Aceitar edições**.

**Poste no chat:** o modo que ficou selecionado.

### M12 · A cronologia do caso · 10:07

**No Claude Code:**

```
Leia todos os documentos de <caso do contencioso>/documentos/ e monte a cronologia do caso: uma linha por evento, com a data e o que aconteceu. Se dois documentos derem datas diferentes para o mesmo fato, aponte.
```

**Confira:** ele aponta um fato com duas datas diferentes. Abra os dois documentos e confira com os próprios olhos. **Poste no chat:** o fato e as duas datas.

## A base: o segundo cérebro

### M13 · Uma ficha por dentro · 10:17

Toda página que a IA escreve tem: um cabeçalho (de onde veio, quando foi conferido), o **estado atual** em cima e o **log** embaixo. **Faça:** abra `clientes/aldeia-participacoes/cliente.md` e ache as três partes.

### M14 · O arquivo de instruções · 10:24

O `CLAUDE.md` e o `AGENTS.md` são lidos no começo de toda conversa. Eles pedem, não travam. **Faça:** abra os dois, na raiz da pasta, e leia os títulos.

### M15 · Grill 1: quem é o escritório · 10:30

A IA não inventa quem você é: ela entrevista, uma pergunta por vez, e escreve o arquivo.

**No Claude Code:**

```
Faça o grill do escritório.
```

Clique nas mesmas opções que o instrutor; as respostas estão em `aula/respostas-do-tiago.md`. No fim, autorize a gravação.

**Confira:** existe `fundacao/escritorio.md`. **Poste no chat:** o que faltou perguntar, ou "nada". **Se travou:** sem opções de clicar, cole as respostas do arquivo.

### M16 · As fichas do cliente e do caso · 10:40

O documento original não se mexe; a IA escreve fichas que apontam para ele.

**No Claude Code:**

```
Compile a ficha do cliente e a ficha do caso de <caso do contencioso>, a partir dos documentos, nos modelos de conhecimento/modelos/.
```

Depois, o mesmo com `<caso extrajudicial>`.

**Confira:** `cliente.md` na pasta do cliente e `caso.md` na do caso. **Poste no chat:** o contato principal da ficha.

### M17 · O e-mail que muda o estado · 10:54

Chegou um e-mail que muda o contato e o valor. A skill `processar-entrada` dá ao arquivo um nome pela regra da casa (`fundacao/nomenclatura.md`), arquiva no caso e atualiza a ficha: o que vale hoje substitui o antigo em cima; o que aconteceu entra no log.

**No Claude Code:**

```
Copie o arquivo aula/<cliente>/email-muda-estado.md para entrada/ e processe o que está em entrada/.
```

Aprove os comandos. Faça primeiro com o cliente do contencioso; depois com o do extrajudicial.

**Confira:** o e-mail está em `documentos/` do caso com o nome `11__...__EMAIL__...`; o script disse que os nomes seguem a regra; o topo da ficha mudou; o log ganhou uma linha. **Poste no chat:** o nome novo e o contato que ficou.

### M18 · Os três testes · 11:02

As perguntas estão em `aula/<cliente>/perguntas-de-teste.md` (use o cliente do contencioso).

1. **Rastreio:** faça a pergunta de rastreio e acrescente "de qual arquivo veio?".
2. **Decisão:**

**No Claude Code:**

```
Por que o êxito em contencioso tem piso de 10%, e o que nos faria rever essa regra?
```

3. **Armadilha:** faça a pergunta-armadilha aqui. Depois, na aba **Chat**, numa conversa nova, cole a transcrição do primeiro atendimento (o documento `01__...` de `documentos/`) e faça a mesma pergunta.

**Confira:** no Code, "a base não diz". **Poste no chat:** as duas respostas da armadilha, e se cada uma disse de onde tirou.

### Fim do bloco: se você ficou para trás

**No Claude Code:**

```
Copie aula/retomada/fundacao/escritorio.md para fundacao/escritorio.md.
```

As fichas, refaça com o pedido do M16.

### Intervalo · 11:11

Volta às 11h31. Se ainda não entrou no Jusratio pelo navegador, faça o login agora.

## As regras

### M20 · Grill 2: o que exige o seu visto · 11:31

Cada ação tem um **raio de dano**: ler, rascunhar, enviar, protocolar, pagar. Quanto de autonomia dar é decisão sua.

**No Claude Code:**

```
Faça o grill das regras.
```

Mesmas opções que o instrutor (`aula/respostas-do-tiago.md`). Na última pergunta, responda **"agora não"**.

**Confira:** existe `fundacao/regras.md`. **Poste no chat:** o primeiro degrau que ficou como "nunca".

### M21 · O modo de plano · 11:40

No modo **Plano**, ele mostra o plano antes de mexer em qualquer coisa.

1. No seletor, escolha **Plano** e cole:

**No Claude Code:**

```
Escreva em <caso do contencioso>/trabalho/ um resumo de uma página do caso, para o sócio.
```

2. Aprove o plano e veja o arquivo sair.
3. Volte para **Aceitar edições**.

**Poste no chat:** quantos passos o plano tinha.

### M22 · A trava da fundação · 11:47

A **regra escrita** pede; a **permissão** é configuração que o app aplica.

1. Crie a trava:

**No Claude Code:**

```
Crie uma regra de permissão nesta pasta para o app sempre me perguntar antes de editar qualquer arquivo dentro de fundacao/.
```

2. Aprove. Depois teste:

**No Claude Code:**

```
Acrescente no fim de fundacao/redacao.md uma linha dizendo que, nos e-mails, chamamos o cliente de "você".
```

3. O app pergunta: **recuse**.

**Confira:** `.claude/settings.json` ganhou uma regra com `fundacao`. **Poste no chat:** se o app perguntou.

### M23 · A terceira trava, o hook · 11:56

O **hook** é um programa que o app roda sempre, num momento fixo, sem depender de a IA lembrar. Você vê um funcionando no sábado. **A regra pede; a permissão pergunta ou proíbe; o hook confere.**

### M24 · Operar bem · 11:58

Uma sessão por tarefa. Olhe o medidor da mesa no painel da sessão. Antes de fechar, atualize o "Onde paramos" do caso. **Faça:** abra uma sessão nova e veja o medidor quase vazio.

### Fim do bloco: se você ficou para trás

**No Claude Code:**

```
Copie aula/retomada/fundacao/regras.md para fundacao/regras.md e aula/retomada/settings.json para .claude/settings.json.
```

## O conector: o Jusratio

### M25 · Onde mora a verdade · 12:02

Um **conector (MCP)** liga a IA a um sistema de fora. Processo e prazo moram no tribunal; a base guarda a conclusão e o ponteiro.

### M26 · Ligar o Jusratio · 12:08

1. No app: **Configurações**, **Conectores**, **Adicionar**, busque **Jusratio**, entre com a sua conta e autorize.
2. Volte à aba Code e cole:

**No Claude Code:**

```
Pelo Jusratio, ache uma súmula do STJ sobre o tema principal de <caso do contencioso> e me dê o enunciado e o link.
```

**Poste no chat:** "ligado", ou o erro. O plano gratuito tem poucos créditos: economize.

### M27 · Conferir as citações · 12:14

A peça só cita o que está na pasta de fundamentação, depois de conferido. Cada citação recebe uma nota: confirmada, substituível, forçada, inexistente ou sem precedente direto.

**No Claude Code:**

```
Use o Jusratio para conferir as três citações do rascunho do estagiário que está em <caso do contencioso>/documentos/. Para cada uma, diga se existe, se diz o que o rascunho afirma e se decide o ponto para o qual foi citada, e dê uma nota: confirmada, substituível, forçada, inexistente ou sem precedente direto. Grave em <caso do contencioso>/fundamentacao/ só o que for confirmado, com o texto oficial e o link.
```

**Confira:** a tabela com as três notas, e `fundamentacao/` só com a confirmada. Se o Jusratio não achar um artigo de lei, confira no planalto.gov.br. **Poste no chat:** as citações vetadas e o motivo. **Se travou:** a conferência pronta está em `aula/retomada/<cliente>/conferencia-das-tres-citacoes.md`.

## A primeira skill

### M28 · Skill e playbook · 12:29

Uma **skill** é o manual de uma tarefa: nome, descrição e passos. O Claude a usa sozinho quando o pedido combina com a descrição. **Faça:** abra `.claude/skills/` (pasta oculta: Cmd + Shift + ponto) e o `SKILL.md` de uma skill. Leia a descrição.

### M29 · A cronologia vira skill · 12:34

Primeiro faça do jeito que você quer sempre; depois, peça que vire skill.

**No Claude Code:**

```
Refaça a cronologia de <caso do contencioso>, em tabela, do mais antigo para o mais novo, com uma coluna para o documento de origem, e com as divergências numa seção separada no fim.
```

**No Claude Code:**

```
Agora transforme isso numa skill desta pasta, chamada cronologia-do-caso, para eu usar em qualquer caso.
```

Abra uma **sessão nova** e teste:

**No Claude Code:**

```
Faça a cronologia de <caso extrajudicial>.
```

**Confira:** existe `.claude/skills/cronologia-do-caso/SKILL.md`. **Poste no chat:** quantas linhas a tabela tem e a divergência que apontou. **Se travou:** peça para copiar `aula/retomada/skills/cronologia-do-caso` para `.claude/skills/`.

### M30 · A ata da reunião · 12:47

**No Claude Code:**

```
Faça a ata da reunião de primeiro atendimento de <caso extrajudicial>.
```

**Confira:** a ata em `trabalho/` do caso e as promessas em `pendencias.md`. **Poste no chat:** uma promessa do escritório.

### M31 · O que você já tem · 12:55

Hoje: a **base**, as **regras**, um **acesso** e o primeiro **procedimento**. No sábado: rotinas, controle, documento grande e ajudantes em paralelo. **Para casa:** num caso que não foi votado, rode a cronologia (com a sua skill), as fichas e a ata. **Guarde a pasta.** **Poste no chat:** uma coisa que você vai usar segunda-feira.

## Glossário

### As palavras da imersão · consulta

Em ordem alfabética, com o andar do prédio onde cada uma mora. O ebook traz o glossário completo, no capítulo 9.

| Palavra | O que é | Andar |
|---|---|---|
| Agente | O modelo com ferramentas, trabalhando em laço até terminar | Motor |
| Agentic OS, Sistema Operacional Agêntico | O prédio inteiro, montado para um escritório | O prédio |
| Alucinação | A IA afirma com segurança algo que não existe | Problema 1 |
| Arquivo de instruções | `CLAUDE.md` e `AGENTS.md`: lidos no começo de toda sessão | Regras |
| Commit | Uma foto da pasta inteira, com data e uma frase do que mudou | Git |
| Conector, MCP | O fio padrão entre a IA e um sistema | Acessos |
| Conferente | Quem confere não é quem escreveu | Controle |
| Conhecimento | O que vale para além de um caso | Base |
| Engenharia de contexto | Decidir o que vai para a mesa | Coluna do contexto |
| Especificação | O plano antes da tarefa longa | Procedimentos |
| Estado e evento | O que vale hoje em cima; o que aconteceu embaixo | Base |
| Evolução | A correção vira regra, e a próxima tarefa já começa sabendo | Coluna da evolução |
| Ferramenta | Uma ação fora da conversa | Acessos |
| Fonte e página | O original, intacto; a ficha que aponta para ele | Base |
| Git, GitHub, repositório, clonar | O histórico da pasta; o site onde ele fica; a pasta com histórico; baixar com o histórico | Antes do prédio |
| Grill | A entrevista que tira o conhecimento da sua cabeça e escreve o arquivo | Base e Regras |
| Grounding | Ancorar o texto numa fonte que se confere | Acessos |
| Guardrail | Qualquer trava: regra, permissão, hook | Controle |
| Harness | A engenharia em volta do modelo | O prédio |
| Hook | Programa que o app roda sempre, num momento fixo | Controle |
| Janela de contexto | A mesa: tudo o que o modelo vê agora | Coluna do contexto |
| Markdown (`.md`) | Texto simples com umas marcas | A pasta |
| Memória | O que o escritório viveu: episódica, semântica, procedural, institucional | Base |
| Memória automática | O caderno que o Claude preenche sozinho; desligado no kit | Base |
| Modelo, LLM | O motor: lê e escreve; alugado e trocável | Motor |
| Modo de permissão | Quanto o Claude faz sem perguntar: Plano, Manual, Aceitar edições, Auto, Ignorar permissões | Regras |
| Orquestrador, subagente | Quem divide o trabalho; o ajudante com a própria mesa | Coluna da orquestração |
| Permissão | Configuração da pasta que o app aplica: permitir, perguntar ou negar | Controle |
| Playbook | O que a casa faz numa tarefa | Base |
| RAG, embeddings | Buscar o trecho certo numa base enorme | Base (parte 3) |
| Raio de dano | Ler, rascunhar, enviar, protocolar, pagar | Regras |
| Rotina, tarefa agendada | O que roda sem ninguém pedir | Rotinas |
| Script | Programa dentro da skill | Procedimentos |
| Segundo cérebro | O apelido da Base | Base |
| Skill | O manual de uma tarefa, que o Claude usa sozinho | Procedimentos |
| Token | O pedacinho de palavra com que se mede a mesa e o consumo | Coluna do contexto |
