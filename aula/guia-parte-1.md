# Parte 1: a base e o motor

> Domingo, 13/12/2026, das 9h às 14h10, com intervalo das 11h05 às 11h25. Este é o manual da aula: leia a seção "Comece por aqui" antes das 9h e deixe o guia aberto ao lado do app do Claude durante a aula. Cada passo explica o que está acontecendo e por quê, o que fazer, o que conferir e o que postar no chat. O [ebook da imersão](https://imersao-ia-advogados.vercel.app/ebook/) aprofunda tudo, para ler com calma depois.

## Comece por aqui

### Boas-vindas: o que é esta aula e como usar este guia · leia antes da aula

Você provavelmente já usa IA no escritório. Pede um resumo, revisa um e-mail, pede uma primeira versão de uma cláusula. E provavelmente já sentiu o limite: a resposta sai bem escrita, mas genérica; às vezes cita um artigo que não existe; cada conversa começa do zero, e você explica o caso de novo; o documento longo, colado inteiro, vira uma resposta pior em vez de melhor.

Esta imersão parte de uma ideia simples: **o problema não é a inteligência do modelo. É a falta de uma estrutura em volta dele.** Nos últimos anos, todo mundo aprendeu a pedir melhor. O próximo salto não está no pedido; está na arquitetura. Em vez de aprender mais um truque de chat, você vai montar, na sua própria máquina, o ambiente em que a IA trabalha bem: uma pasta com o que o escritório sabe, as regras do que exige o seu visto, os procedimentos de como cada coisa é feita, as conexões com fontes que se conferem e o controle de quem confere. Esse conjunto tem nome técnico, **harness**, e nesta imersão ele tem a forma de um prédio.

Hoje você monta esse prédio num **escritório fictício**, o Farol & Ponte Advogados, que vem pronto no **starter kit** que você vai baixar. Ele é o seu ensaio: você erra à vontade, com clientes e casos inventados. Depois da imersão, o mesmo kit vira a **fundação do seu próprio escritório**: você troca o escritório fictício pelo seu, peça por peça, com as suas respostas. É por isso que cada passo de hoje vem com o porquê: no seu escritório, você vai refazer cada um deles sozinho.

**Como usar este guia.** Ele é o manual da aula, na ordem em que a aula acontece. Deixe-o aberto numa aba do navegador, ao lado do app do Claude. Cada momento tem a mesma estrutura:

| Marca | O que quer dizer |
|---|---|
| **O que está acontecendo** | A explicação: o que é, e por que estamos fazendo isso agora |
| **Faça** | Os passos no app. Os pedidos ao Claude vêm numa caixa com o botão **Copiar**: copie e cole, sem reescrever |
| **Confira** | O que deve aparecer na sua tela se deu certo |
| **Poste no chat** | Uma resposta de uma linha, no chat da transmissão. É assim que o instrutor sabe se a turma está junta |
| **Se travou** | O que fazer se não deu certo |
| **Para onde vamos** | A ponte para o próximo passo: por que ele vem agora |

Você não vai digitar comandos de computador. Tudo é feito conversando com o Claude e aprovando o que ele propõe. Se ficar para trás, não tente alcançar no meio de um passo: no fim de cada bloco, este guia tem um pedido que traz o resultado pronto daquele ponto.

**Para onde vamos:** antes de qualquer coisa, o mapa do dia, para você saber o que vem hoje, o que fica para sábado e o que fica para depois.

### O mapa: o que vamos ver hoje, no sábado e depois · índice

A imersão constrói o prédio em quatro partes. As duas primeiras montam a versão completa e simples, que um advogado consegue montar, explicar e manter sozinho. As duas últimas são a continuação, para quem quiser ir além.

| Parte | Quando | Tema | O que você constrói |
|---|---|---|---|
| **1** | **Hoje, domingo 13/12** | **A base e o motor** | A pasta do escritório, a base de conhecimento, as regras e as permissões, um conector de jurisprudência e o primeiro procedimento (skill) |
| 2 | Sábado, 19/12 | A operação | Documento grande, ajudantes em paralelo, e-mail e agenda, a proposta completa, o controle de qualidade, as rotinas, e a passagem do escritório fictício para o seu |
| 3 | A definir | O conhecimento em escala | Busca, RAG e grafo, para quando a base passar de centenas de documentos |
| 4 | A definir | O sistema em produção | Agentes na nuvem, rotinas sem o computador ligado, equipe e auditoria |

**Hoje, momento a momento.** O dia tem duas metades: até o intervalo, entender; depois, construir.

| Horário | Bloco | O que acontece | Por que importa |
|---|---|---|---|
| 9:00 | Abertura | Boas-vindas, o kit na sua máquina, uma demonstração, a votação dos casos | Todo mundo com a mesma pasta, e a primeira prova de que o que muda o resultado é o que está em volta do modelo |
| 9:36 | O problema | O que é um modelo de IA, por que ele erra no direito brasileiro, e a janela de contexto | Sem entender os dois problemas, as peças do prédio parecem burocracia |
| 10:00 | A solução | A ponte com a engenharia de software, o associado sem memória, o harness e o prédio | A imagem que organiza todo o resto |
| 10:11 | O vocabulário | Cada palavra no andar em que mora: harness, agentic OS, skill, script, hook, guardrail, MCP e as outras | Para você reconhecer qualquer novidade e saber onde ela entra |
| 10:31 | O caminho | Uma tarefa atravessando o prédio, e as quatro partes da imersão | Para ver as peças trabalhando juntas |
| 10:38 | A arquitetura | A pasta do escritório: cinco gavetas, a pasta de um caso, as sete regras | É onde o prédio mora no seu computador |
| 10:53 | O starter kit | O que tem dentro, como usar hoje e como vira o seu escritório | O seu material de trabalho |
| 11:05 | Intervalo | 20 minutos | |
| 11:25 | A tela e o primeiro trabalho | Como ler a tela do Claude Code, o que aprovar, e a cronologia de um caso | O primeiro trabalho de verdade, para sentir o laço do agente |
| 11:42 | A base | O segundo cérebro: o arquivo de instruções, a entrevista sobre o escritório, as fichas, estado e evento, os três testes | O andar que resolve "ele não sabe quem somos" e "ele esquece" |
| 12:40 | As regras | A entrevista sobre o que exige o seu visto, os modos de permissão, a trava da fundação e o hook | O andar que resolve "o que ele pode fazer sozinho" |
| 13:11 | O acesso | O conector do Jusratio, a citação conferida e a pasta de fundamentação | O andar que resolve a citação inventada |
| 13:38 | O procedimento | A primeira skill, criada por você, e uma skill pronta de reunião com cliente | O andar que resolve "fazer igual toda vez" |
| 14:04 | Fechamento | O que você já tem, a tarefa de casa, e o sábado | |

**O que fica para sábado, e por quê.** Hoje você monta os andares de baixo, porque todo o resto se apoia neles. No sábado: o processo de centenas de páginas (como dividir para a IA ler bem), os ajudantes que trabalham em paralelo, o e-mail e a agenda ligados ao Claude, a proposta de honorários completa até o Word, o conferente que revisa o que outro escreveu, as rotinas que rodam sozinhas, e o roteiro para montar o seu escritório a partir do kit.

**O que fica para as partes 3 e 4.** Busca em bases enormes (RAG), sistemas rodando na nuvem sem o seu computador, trabalho em equipe e auditoria. Pedem terminal ou servidor; por isso vêm depois.

**Para onde vamos:** antes da aula, uma leitura de dez minutos: a história inteira, do problema à solução, em resumo. O ebook completo você lê com calma depois.

### A aula em uma história: o resumo do ebook · leitura de 10 minutos

**1. O que é um modelo de IA, de verdade.** ChatGPT, Claude e Gemini funcionam sobre um **modelo de linguagem**, ou **LLM** (do inglês *large language model*). É um programa treinado com uma quantidade enorme de texto para prever a próxima palavra, e depois ajustado para conversar como um assistente. Pense no corretor automático do celular, treinado em quase tudo o que já se escreveu. Isso o torna excelente para escrever, resumir e argumentar. Mas guarde a palavra **prever**: o modelo não consulta uma base oficial antes de responder. Ele escreve o texto mais provável.

**2. Por que o modelo puro não serve para atuar com a lei brasileira.** Esses modelos são generalistas, treinados com textos de muitos países e de muitas épocas. Conhecer direito tem degraus: os conceitos; o ordenamento brasileiro; a lei **vigente numa data** (a lei muda, e o modelo foi treinado até uma data); como os tribunais leem aquela lei (súmulas, temas repetitivos, a jurisprudência do STJ, do STF e do tribunal local); e, por fim, a aplicação aos documentos do **seu** caso. O modelo vai bem nos dois primeiros degraus. Daí para cima, não tem como saber sozinho: não sabe se o artigo foi alterado, não sabe se a súmula foi cancelada, não leu os autos. Quando falta a informação, ele não para: completa com o que soa certo. Isso tem nome: **alucinação**. É o artigo que não existe, a súmula atribuída ao tribunal errado, o entendimento superado apresentado como pacífico, tudo com a mesma segurança de uma resposta certa. O perigo não é só o erro; é o erro bem escrito. **Uma petição bem escrita não é uma petição correta.**

**3. O segundo problema: a mesa.** O trabalho do advogado é ligar um documento ao outro. E o modelo tem um limite para isso: a **janela de contexto**, que aqui chamamos de **mesa**. Tudo o que o modelo considera ao responder precisa estar em cima da mesa: as instruções, a conversa inteira, cada documento colado ou aberto. A mesa tem borda. E quanto mais cheia, pior: fica mais cara (a conversa inteira é reenviada a cada pedido, e isso consome o seu plano), o que está no meio é mais esquecido, o velho se mistura com o novo. Quando a mesa enche, o próprio sistema resume a conversa, e detalhes se perdem. Por isso colar o processo inteiro no chat e conversar a manhã toda sobre ele dá resultados piores, não melhores.

**4. Os cinco sintomas.** No dia a dia, os dois problemas aparecem assim: a IA **lê demais** (o processo inteiro colado), **lê a coisa errada** (a minuta velha, o honorário antigo), **esquece** (você reexplica o caso todo dia), **trabalha em fila** (quarenta documentos numa conversa só) e **não confere** (quem escreveu revisa o próprio texto). Nenhum deles é falta de inteligência.

**5. O que a engenharia de software já aprendeu.** O programador que mexe num sistema de milhares de arquivos tem exatamente os mesmos dois problemas. E já aprendeu cinco coisas: **especificar** antes de executar; dar o **contexto certo**, não o máximo; deixar a **base fora da mesa** e buscar só o que a tarefa pede; dividir entre **especialistas**; e **conferir fora do texto**, com um instrumento, não com a opinião de quem escreveu. Tudo isso se transporta para o escritório.

**6. A solução: o associado brilhante e sem memória.** Imagine que o escritório contratou um associado brilhante. Sabe direito como poucos, mas não conhece o escritório e, no dia seguinte, esqueceu tudo. Para ele trabalhar bem, você entrega: o acervo da casa, as regras do que precisa de visto, o manual de como cada coisa é feita, os acessos aos sistemas, a pauta do dia e alguém que confere antes de sair. **O modelo de IA é esse associado.** E o conjunto do que você entrega a ele tem um nome técnico: **harness**, a estrutura em volta do modelo. A própria Anthropic usa a palavra para o Claude Code. O harness não deixa o modelo mais inteligente; deixa mais útil.

**7. O prédio.** Nesta imersão, o harness tem a forma de um prédio:

- no **subsolo**, o **motor**: o modelo de IA, alugado e trocável. Hoje o Claude; amanhã, outro;
- seis **andares**, cada um apoiado no de baixo: **base** (o que o escritório sabe), **regras** (o que exige o seu visto), **procedimentos** (como cada coisa é feita), **acessos** (onde a IA pode entrar), **rotinas** (o que roda sem ninguém pedir) e **controle** (quem confere);
- três **colunas** que atravessam todos os andares: **contexto** (o que vai para a mesa em cada tarefa), **orquestração** (quem faz o quê, em que ordem) e **evolução** (a sua correção vira regra, e a próxima tarefa já começa sabendo);
- no **telhado**, **você**: decide, aprova e corrige. Nada que não se desfaz sai sem você.

O prédio inteiro, montado para um escritório, a gente chama de **Sistema Operacional Agêntico**, ou **Agentic OS**. Não é um produto que se compra nem uma categoria técnica padronizada: é o nome da arquitetura que esta imersão propõe. E a base tem um apelido: **segundo cérebro**, a parte que é inteiramente sua e que vale com qualquer IA.

**8. As palavras que você vai ouvir.** Cada uma mora num andar do prédio. O momento M09b passa por todas com calma, e o glossário no fim deste guia tem a lista completa. As principais:

- **Agente:** o modelo com ferramentas, trabalhando em laço (lê, age, confere, repete) até terminar. No chat, a IA responde; o agente executa. O Claude Code é um agente.
- **Skill:** um procedimento escrito, o manual de uma tarefa. Um arquivo com nome, descrição e passos; o Claude usa sozinho quando o seu pedido combina com a descrição. É o andar dos procedimentos.
- **Script:** um pequeno programa que vai dentro de uma skill, para o que tem de sair igual toda vez, como gerar o Word com o papel timbrado do escritório.
- **Conector, ou MCP:** o fio que liga a IA a um sistema de fora (jurisprudência, e-mail, agenda). MCP é o nome do padrão; a Anthropic compara a uma tomada USB-C.
- **Grounding:** ancorar o que a IA escreve numa fonte que se confere. A IA argumenta; quem diz se a lei existe é a fonte oficial.
- **Guardrail:** o nome genérico de qualquer trava. Na imersão são três, em escada: **a regra pede** (é texto, e a IA pode esquecer); **a permissão pergunta ou proíbe** (é configuração, e o app aplica); **o hook confere** (é um programa que roda sempre, num momento fixo, sem depender de a IA lembrar).
- **Subagente:** um ajudante com a própria mesa, que lê um documento e devolve só o resumo, para a conversa principal não encher. É a coluna da orquestração, no sábado.

**9. Onde o Claude Code entra, e por que uma pasta.** O app do Claude tem três abas. **Chat** é a conversa que você conhece. **Cowork** é um agente para trabalho de escritório, que roda num ambiente da Anthropic. **Code**, o Claude Code, é o agente que trabalha direto numa pasta do seu computador. A aula é na aba Code porque nela o prédio inteiro mora numa pasta sua, em arquivos de texto que você lê, corrige e leva para qualquer outra IA. **Alugue a inteligência; seja dono do contexto.**

Mais detalhes, exemplos e o glossário completo estão no [ebook da imersão](https://imersao-ia-advogados.vercel.app/ebook/), para ler com calma depois da aula.

**Para onde vamos:** o material com que você vai trabalhar o dia inteiro, e que depois vira o seu escritório: o starter kit.

### O starter kit: o seu ensaio e a semente do seu escritório · leia antes da aula

**O que é.** O starter kit é uma pasta, publicada no GitHub (https://github.com/cneeducacao/escritorio-farol-ponte), com um escritório de advocacia **fictício** já montado na arquitetura da imersão: o **Farol & Ponte Advogados**, de direito empresarial, com dois sócios (um de consultivo societário e contratual, outro de contencioso cível e empresarial), política de honorários, identidade visual, posições da casa, clientes e quatro casos com dez documentos cada. Tudo inventado.

**Por que um escritório fictício.** Três motivos. Todos começam da mesma pasta, igual à do instrutor, e a turma anda junta. Ninguém expõe documento de cliente de verdade numa aula. E dá para errar à vontade.

**O que tem dentro.**

| Parte | O que é | Andar do prédio |
|---|---|---|
| `fundacao/` | Quem é o escritório, as regras, o preço, o jeito de escrever, as posições, as decisões e a regra de nomes dos documentos | Base e Regras |
| `conhecimento/` | Playbooks (como a casa faz uma proposta) e modelos (as fichas de cliente, de caso, a ata) | Base |
| `clientes/` | Os clientes e os casos, cada caso com `documentos/`, `fundamentacao/` e `trabalho/` | Base |
| `entrada/` | Onde chega o que ainda não foi arquivado | Base |
| `rotinas/` | As rotinas, no sábado | Rotinas |
| `CLAUDE.md` e `AGENTS.md` | As instruções que o Claude lê no começo de toda conversa | Regras |
| `pendencias.md` | A lista do que espera por você | Controle |
| `.claude/skills/` | Sete procedimentos prontos: verificar o ambiente, as duas entrevistas, processar a entrada, a reunião com cliente, a proposta de honorários e o gerador de Word | Procedimentos |
| `.claude/settings.json` | A configuração da pasta (a memória automática do Claude vem desligada, para a única memória ser a que você lê) | Controle |
| `MAPA-DO-KIT.md` | Uma linha por peça: o que é, por que está ali e o que trocar no seu escritório | |
| `aula/` | Material da imersão, não do escritório: este guia, as respostas das entrevistas, um e-mail por caso, a pasta de retomada | |

A fundação vem **quase** pronta: faltam dois arquivos, `escritorio.md` (quem somos) e `regras.md` (o que exige visto). Eles nascem hoje, por entrevista, porque são exatamente os dois que você vai ter de escrever para o seu escritório.

**Como ele vira o seu escritório.** Depois da imersão, você baixa o kit de novo, numa pasta nova, e troca o fictício pelo real, nesta ordem (está no `MAPA-DO-KIT.md`):

1. No `AGENTS.md`, troque o "Quem somos" pelo seu escritório.
2. Refaça a entrevista do escritório (`grill-escritorio`) com as suas respostas de verdade.
3. Refaça a entrevista das regras (`grill-regras`) com o que você exige de visto.
4. Troque a política de honorários pelos seus valores e regras.
5. Troque a identidade visual pelas suas cores e fontes; o Word passa a sair com o seu papel.
6. Reescreva o padrão de redação, as posições e três decisões reais da casa, e ajuste a tabela de tipos de documento da `nomenclatura.md` aos documentos que você recebe.
7. Apague os clientes fictícios e comece pelos seus, um cliente por vez.

As skills e a estrutura você mantém: elas leem a sua fundação. A passagem do fictício para o real é feita com calma no fim do sábado, e a pasta do seu escritório vai para um repositório **privado** no GitHub, só seu.

**Para onde vamos:** para chegar à aula com tudo funcionando, o que instalar e quais contas criar.

### Antes das 9h: o que instalar e quais contas criar · passo a passo

São seis passos, cerca de 30 minutos. Se travar em algum, não se preocupe: os primeiros minutos da aula são para conferir o ambiente de todos juntos.

**1. O app do Claude para computador.** É nele que a aula acontece, na aba **Code**.

- Baixe em **claude.com/download** e entre com a sua conta. Funciona em Mac (macOS 13 ou mais novo) e Windows (10 ou mais novo).
- É preciso um **plano pago** do Claude: o gratuito não abre a aba Code. Nos dias de aula vamos usar bastante, e isso consome o limite do plano: **recomendamos o plano Max** para esses dias; com o Pro, você pode bater no limite no meio da aula.
- *Por quê:* a aba Code é a que trabalha direto numa pasta do seu computador. Sem ela, não há prédio.

**2. O Python.** *Por quê:* algumas skills usam um pequeno programa (um script) para gerar documentos em Word com a identidade visual do escritório. O Python é o que roda esse programa.

- **Mac:** muitos já têm. O passo 6 confere.
- **Windows:** baixe a versão mais recente em **python.org/downloads**. **Na primeira tela do instalador, marque "Add python.exe to PATH"** antes de clicar em instalar. Sem isso, o Claude não encontra o Python.

**3. O Git.** *Por quê:* o Git guarda o histórico da sua pasta, como uma foto de cada versão, para você saber o que mudou e voltar atrás. E é por ele que você baixa o kit.

- **Windows:** baixe em **git-scm.com** e instale, aceitando as opções que já vêm marcadas.
- **Mac:** o passo 6 confere; se faltar, o próprio sistema oferece a instalação numa janela. É só aceitar.

**4. Uma conta no GitHub,** em **github.com**, gratuita. *Por quê:* o GitHub é o site onde o kit está publicado. Para baixar o kit hoje, a conta não é obrigatória, mas no sábado você vai guardar a pasta do seu escritório num repositório privado lá. Crie agora, com calma.

**5. Uma conta no Jusratio,** em **jusratio.com.br**, no plano gratuito, sem cartão. *Por quê:* o Jusratio é uma ferramenta de jurisprudência que se liga ao Claude como conector. Hoje, por volta das 13h15, você vai usá-lo para conferir se as citações de um rascunho existem e dizem o que o rascunho afirma. O plano gratuito tem poucos créditos por mês: guarde para a aula.

**6. O teste.**

- Crie uma pasta vazia chamada `teste-imersao`. Não use uma pasta dentro do OneDrive, do iCloud, do Dropbox ou do Google Drive.
- Abra o app do Claude, clique na aba **Code**, escolha a pasta `teste-imersao` e cole:

```
Verifique se o Python 3.9 ou mais novo e o Git estão instalados neste computador e me diga as versões. Se faltar algum, me explique como instalar, passo a passo, para alguém que não programa. Não rode nenhum comando de instalação sem me perguntar antes.
```

- O Claude vai pedir a sua permissão para olhar o computador. Pode aprovar. Se ele disser que está tudo certo, você está pronto. Repare no que aconteceu: ele propôs, você aprovou. É assim o dia inteiro.

**Lista final, para conferir:**

| Item | Pronto? |
|---|---|
| App do Claude instalado, com plano pago, e a aba Code abrindo | |
| Python instalado (no Windows, com o PATH marcado) | |
| Git instalado | |
| Conta no GitHub | |
| Conta no Jusratio, com login funcionando no navegador | |
| O teste na pasta `teste-imersao` respondeu as versões | |

**Para onde vamos:** os quatro casos do escritório fictício, entre os quais a turma vai votar no começo da aula.

### M00 · Os quatro casos e o que você vai usar · antes das 9h

A aula inteira acontece em cima de casos concretos, porque conceito sem caso não fica. São quatro casos empresariais do escritório fictício, dois de contencioso e dois extrajudiciais; a turma escolhe um de cada grupo, e todo mundo trabalha nos mesmos dois.

**O que está acontecendo:** a aula inteira acontece numa pasta de um escritório de advocacia **fictício**, o Farol & Ponte Advogados. Nomes, clientes, valores e documentos foram inventados. A turma vai votar em dois casos, um de cada grupo, e todos trabalham nesses dois.

| Grupo | Caso | Pasta |
|---|---|---|
| Contencioso | 1. Rota Norte Logística: cobrada em R$ 380 mil por um fornecedor de pneus; a defesa está no lote com defeito que foi devolvido | `clientes/rota-norte-logistica/2026-12-acao-de-cobranca` |
| Contencioso | 2. Laticínios Campo Firme: o sócio minoritário, de 30%, quer sair; dissolução parcial e apuração de haveres | `clientes/campo-firme-laticinios/2026-12-dissolucao-parcial` |
| Extrajudicial | 3. Moinho Serra Clara: três irmãos sócios precisam de acordo de sócios e de uma holding antes da entrada de um fundo | `clientes/moinho-serra-clara/2026-12-acordo-de-socios` |
| Extrajudicial | 4. Agrovale Distribuidora: due diligence tributária e societária antes de comprar a Embalagens Serrana | `clientes/agrovale-distribuidora/2026-12-due-diligence-embalagens-serrana` |

Nos pedidos deste guia, onde aparecer `<caso do contencioso>` ou `<caso extrajudicial>`, troque pela pasta inteira do caso votado, como está na coluna da direita. Onde aparecer `<cliente>`, use o nome da pasta que vem logo depois de `clientes/`, inteiro: por exemplo, `rota-norte-logistica`.

**Faça:** tenha aberto o app do Claude (aba **Code**), este guia e o chat da transmissão.

**Para onde vamos:** começa a aula: o que vamos fazer hoje, e o primeiro passo prático, baixar o kit.

## Entender: o problema, a solução e o que vamos construir

### M01 · Boas-vindas e o que vamos fazer hoje · 9:00

Começamos combinando o jogo: o que você vai construir, em que ordem, e como acompanhar sem se perder.

**O que está acontecendo:** hoje você monta, na sua máquina, o sistema de um escritório que trabalha com IA: uma pasta com o que o escritório sabe, as regras, os procedimentos e os acessos. O instrutor demonstra num escritório fictício; você repete na mesma pasta. Você não digita comandos: conversa com o Claude e aprova o que ele propõe.

O dia tem duas metades:

| Quando | O quê |
|---|---|
| 9h às 11h05 | **Entender.** O kit na sua máquina, uma demonstração, a votação dos casos, os dois problemas da IA na advocacia, a solução (o prédio), todas as palavras que vão aparecer, a arquitetura da pasta e como usar o kit |
| 11h05 às 11h25 | Intervalo |
| 11h25 às 14h10 | **Construir.** A tela do Claude Code, a cronologia de um caso, a base (o segundo cérebro), as regras e as permissões, o conector de jurisprudência e a primeira skill |

- Todo passo termina com uma pergunta de uma linha. Responda no chat: é assim que o instrutor sabe se a turma está junta.
- Ficou para trás? Não tente alcançar no meio do passo. No fim de cada bloco, este guia diz como pegar o resultado daquele ponto, na pasta `aula/retomada/` do kit.
- Montar a base é rápido. Fazer um agente funcionar bem de verdade pede ajuste, e isso você continua em casa.

**Poste no chat:** de onde você está falando e em que área atua.

**Para onde vamos:** a primeira coisa é garantir que todo mundo tem a mesma pasta na máquina.

### M02 · Git, GitHub e baixar o kit · 9:07

Antes de qualquer conceito, todo mundo precisa ter a mesma pasta na máquina. É também o seu primeiro contato com o jeito de trabalhar do dia: você pede, o Claude propõe, você aprova.

**O que está acontecendo:** quando a IA mexe nos seus arquivos, você precisa saber o que mudou e conseguir voltar atrás. O **git** é o histórico da pasta: cada versão guardada é uma foto de todos os arquivos, chamada *commit*, com data e uma frase dizendo o que mudou, como as petições juntadas aos autos. A pasta com histórico é um **repositório**. O **GitHub** é o site onde o repositório fica guardado e compartilhado. Baixar uma cópia com o histórico se chama **clonar**. Você não digita o comando do git: pede ao Claude, ele mostra o comando, e você aprova. Esse é o jeito de trabalhar o dia inteiro: ele propõe, você aprova.

**Faça:** abra o app do Claude, clique na aba **Code**, escolha a pasta `teste-imersao` (a do teste de ontem; se não tiver, crie uma pasta vazia com esse nome) e cole:

```
Baixe com o git o repositório https://github.com/cneeducacao/escritorio-farol-ponte para uma pasta chamada Imersao, dentro da minha pasta de usuário (fora da Área de Trabalho, de Documentos e de qualquer pasta sincronizada com OneDrive, iCloud, Dropbox ou Google Drive). A pasta do kit deve ficar em Imersao/escritorio-farol-ponte. Se o git não estiver instalado, me explique como instalar e pare. No fim, me diga o caminho completo da pasta.
```

O Claude mostra o comando e pede aprovação. Leia e aprove. Anote o caminho que ele disser.

Depois, na aba Code, escolha a pasta `escritorio-farol-ponte` (dentro de `Imersao`, na sua pasta de usuário) como pasta de trabalho e peça:

```
Verifique meu ambiente.
```

**Confira:** uma tabela com Python, Git, o lugar da pasta e os arquivos do kit, cada um com "ok".

**Se travou:** sem o git, abra https://github.com/cneeducacao/escritorio-farol-ponte no navegador, clique em **Code** e depois em **Download ZIP**, descompacte numa pasta `Imersao` dentro da sua pasta de usuário e abra a pasta. O ZIP vem sem o histórico, mas você acompanha a aula. Sem o Python, siga em frente: só a geração de Word não vai funcionar, e ela não é usada hoje.

**Poste no chat:** "pronto", ou a mensagem de erro.

**Para onde vamos:** com o kit na máquina, uma demonstração de por que estamos fazendo tudo isso.

### M03 · Demonstração: da reunião ao Word, três vezes · 9:22

Antes da teoria, uma prova. O instrutor faz o mesmo pedido três vezes, com o mesmo modelo, e muda só o que está em volta dele. Guarde a diferença entre as três respostas: o resto da aula explica por que ela acontece.

**O que está acontecendo:** o mesmo pedido, "prepare a proposta para este cliente", feito três vezes pelo instrutor. Primeiro no chat comum, com a transcrição colada. Depois na aba Code, com a pasta do escritório aberta. Por fim, com um procedimento pronto (uma skill), que vai até o Word. O modelo é o mesmo nas três vezes; o que muda é o que está em volta dele.

**Faça:** só assista. Repare de onde vem o valor da proposta em cada rodada.

**Poste no chat:** qual das três é a que você usa hoje: 1, 2 ou 3.

**Para onde vamos:** você viu que o que muda é o que está em volta do modelo. Agora a turma escolhe os casos com que vai trabalhar.

### M04 · Votação dos dois casos · 9:32

Agora você escolhe com o que vai trabalhar. Os dois casos votados são os que você vai usar em todos os passos de hoje.

**O que está acontecendo:** a turma escolhe um caso de contencioso e um extrajudicial (a tabela está no começo deste guia). Os outros dois ficam para você treinar em casa.

**Poste no chat:** o número do contencioso (1 ou 2) e o do extrajudicial (3 ou 4). Exemplo: "1 e 3".

**Para onde vamos:** casos escolhidos. Agora, um passo atrás: por que isto não é um curso de ferramenta.

### M05 · A enxurrada, o mapa e a tese · 9:36

Um passo atrás, antes de construir: por que esta imersão não é um curso de ferramenta.

**O que está acontecendo:** sai ferramenta nova toda semana, e ninguém acompanha tudo. O que muda toda semana é o modelo e a ferramenta. O que não muda é o que o seu escritório sabe, como trabalha e o que exige antes de algo sair. Isso é seu, e é isso que a imersão organiza. Por isso ela não é um curso de ferramenta: é um mapa, a planta de um prédio, para você reconhecer a próxima novidade e saber em que andar ela entra.

As quatro falhas mais comuns do uso básico: a **citação inventada**; a **resposta genérica**, que serve a qualquer escritório; o **conhecimento preso** numa conversa que você não acha mais; e o **documento colado inteiro**, sem critério.

**A tese da imersão:** nos últimos anos, a gente aprendeu a pedir melhor. **O próximo salto não está no prompt; está na arquitetura.** O problema da IA na advocacia não é falta de inteligência do modelo. É falta de uma estrutura que o deixe trabalhar com fonte que se confere, com o contexto certo, com memória, com os processos do escritório e com controle. Você não vai aprender a conversar melhor com uma IA: vai construir o ambiente em que qualquer IA trabalha bem. Mais no ebook, em "A tese em uma página".

**Poste no chat:** qual das quatro falhas você já viveu, em uma palavra.

**Para onde vamos:** para entender por que as falhas acontecem, o beabá: o que é o modelo e o primeiro problema.

### M06 · Problema 1: o conhecimento jurídico não é confiável · 9:40

Para entender por que a IA erra no direito, é preciso saber o que ela é. Este momento é o beabá, e o primeiro dos dois problemas.

**O que está acontecendo:** primeiro, o beabá; depois, o primeiro problema.

- **Modelo (LLM):** o programa que lê e escreve, treinado com muito texto para prever a próxima palavra, e depois ajustado para ser assistente. É alugado e trocável: hoje Claude, amanhã outro.
- **Chat e agente:** no chat, ele responde; você copia e cola. O **agente** recebe um objetivo e executa os passos, porque tem **ferramentas**: abre arquivo, procura, escreve, confere. Sem ferramentas, o Claude só responde com texto; com ferramentas, ele age.
- **As três abas do app:** Chat é a conversa que você conhece. Cowork é o agente para trabalho de escritório, que roda num ambiente da Anthropic. Code é o **Claude Code**, o agente que trabalha direto numa pasta do seu computador. A aula é na Code porque nela o sistema inteiro mora numa pasta sua.
- **Problema 1, o conhecimento:** os modelos são generalistas, treinados com textos de muitos países. Conhecer direito tem degraus: os conceitos, o ordenamento brasileiro, a lei vigente numa data, como os tribunais a leem, e a aplicação aos documentos do seu caso. O modelo vai bem nos dois primeiros; daí para cima, não tem como saber sozinho, porque não consulta uma base oficial antes de responder: escreve o texto mais provável.
- **Alucinação:** a IA afirma com segurança algo que não existe: artigo inexistente, súmula atribuída ao tribunal errado, entendimento superado apresentado como pacificado. O perigo é o erro bem escrito. **Uma petição bem escrita não é uma petição correta.**
- **Os quatro limites do modelo sozinho:** não lembra (cada conversa começa do zero), não vê (seus arquivos e sistemas), não age (só diz o que deveria ser feito), não confere (não sabe se está certo).
- **O laço:** o agente trabalha em laço: reúne o contexto, age, confere o resultado, e repete até terminar. Todo laço precisa de uma regra de quando parar. E conferir pede um instrumento fora do texto, como a calculadora para a conta: a citação se confere na fonte.

Mais no ebook, capítulo 1.

**Para onde vamos:** o primeiro limite, "não lembra", esconde o segundo problema: a mesa.

### M07 · Problema 2: a janela de contexto · 9:50

O segundo problema é menos óbvio e explica muito do que você já viu dar errado: a conversa que vai piorando, o documento longo que vira resposta rasa.

**O que está acontecendo:** o trabalho do advogado é contextual: não basta conhecer cada documento, é preciso ligar um ao outro. E o modelo tem um limite para isso.

Imagine o associado trabalhando numa **mesa**. Tudo o que ele considera ao escrever está em cima da mesa: as instruções do sistema, o arquivo de instruções da pasta, a conversa inteira, cada arquivo que abriu, o resultado de cada ferramenta. Essa mesa é a **janela de contexto**, a memória de trabalho do modelo. Não é o que ele aprendeu no treino; é o que está diante dele agora. Ela tem borda, e é medida em **tokens**: o modelo não lê letra por letra, lê pedacinhos de palavra. O tamanho da mesa e o consumo do seu plano são contados em tokens.

Cada mensagem, cada resposta e cada arquivo aberto entram na mesa e ficam. Com a mesa cheia:

- **fica mais caro:** a conversa inteira é reenviada a cada pedido, e isso consome o seu plano;
- **acha pior o que está lá:** a Anthropic chama de *context rot*, a podridão do contexto;
- **o que está no meio se perde mais:** um estudo de 2023 ("Lost in the Middle") viu isso nos modelos da época;
- **mistura o velho com o novo:** instrução antiga e documento que não importa atrapalham a tarefa de agora;
- **sobra mais espaço para inventar** (leitura do instrutor, não número de ninguém).

Perto do limite, o Claude Code **resume a conversa** sozinho, e detalhes do começo podem se perder: é como trocar os autos por um memorando escrito pelo próprio associado. Por isso:

- **uma sessão por tarefa:** cada sessão nova começa com a mesa limpa;
- o que vale sempre fica num **arquivo que ele relê**, não na conversa;
- o que ele precisa saber fica na **gaveta** (a pasta do escritório), e ele abre só o que a tarefa pede;
- existe ainda um **caderno** que o Claude preenche sozinho, a memória automática. No kit ela vem desligada, porque o que o escritório sabe tem de estar onde você lê e corrige.

**A conversa é a mesa, que se limpa. A pasta é a gaveta, que é sua.** Mais no ebook, capítulo 1.

**Poste no chat (opcional):** o que está na mesa agora, na sua conversa da verificação de ambiente.

**Para onde vamos:** são esses os dois problemas. No dia a dia, eles aparecem de cinco jeitos.

### M08 · Dois problemas, cinco sintomas; a ponte · 10:00

Com os dois problemas na mão, dá para nomear o que você vê no dia a dia, e perceber que ele não é só seu.

**O que está acontecendo:** os dois problemas, **o conhecimento que não é confiável** e **o contexto mal gerido**, aparecem no dia a dia como cinco sintomas. Nenhum é falta de inteligência. Cada um tem uma peça que o resolve, e você vai montar essas peças.

| Sintoma | O que você vê hoje | A peça | Quando |
|---|---|---|---|
| Lê demais | O processo de 800 páginas colado no chat; a conversa que piora | Instruções curtas, índice, documento dividido por peça, uma sessão por tarefa | hoje e sábado |
| Lê a coisa errada | Cita a minuta velha; responde o honorário antigo | Mapa da pasta, ficha com o que vale hoje em cima, o superado marcado, ordem de onde procurar | hoje |
| Esquece | Reexplicar o caso todo dia | "Onde paramos", lista de pendências, plano em arquivo | hoje |
| Trabalha em fila | Demora e mistura um documento com outro | Ajudantes em paralelo, cada um com a própria mesa | sábado |
| Não confere | Citação inventada, prazo errado | Pasta de fundamentação, conferente que não escreveu o texto, gabarito | hoje e sábado |

**A ponte com a engenharia de software:** o programador que mexe num sistema com milhares de arquivos tem os mesmos dois problemas, e ninguém cola o sistema inteiro numa conversa. A engenharia de software já aprendeu cinco coisas que se transportam para o escritório: **especificar** antes de executar; dar o **contexto certo**, não o máximo; deixar a **base fora da mesa** e buscar só o necessário; dividir entre **especialistas**; e **conferir fora do texto**. A mudança de mentalidade: em vez de entregar o problema inteiro à IA e esperar a solução, a gente constrói a estrutura que organiza o problema. Mais no ebook, capítulo 2.

**Para onde vamos:** para não se perder nas peças, uma imagem só, do começo ao fim: o prédio.

### M09 · O associado, o harness e o prédio · 10:05

Agora a solução. Uma imagem só, que vai acompanhar o resto da imersão.

**O que está acontecendo:** a imagem que atravessa a imersão.

- **O associado sem memória:** o escritório contratou um associado brilhante, que sabe direito como poucos, mas não conhece o escritório e amanhã esquece tudo. O que você entrega a ele? O acervo da casa, as regras do que precisa de visto, o manual de como se faz, os logins, a pauta do dia, e alguém que confere antes de sair. **O modelo de IA é esse associado.**
- **O harness:** a estrutura em volta do modelo que resolve os quatro limites. Lembrar: arquivos que ele relê. Ver: acesso à pasta. Agir: ferramentas. Conferir: testes e revisão. **Não deixa o modelo mais inteligente; deixa mais útil.**
- **O prédio:** no subsolo, o **motor** (o modelo, alugado e trocável). Seis **andares**, cada um apoiado no de baixo: **base** (o que a casa sabe), **regras** (o que exige visto), **procedimentos** (como se faz), **acessos** (onde a IA pode entrar), **rotinas** (o que roda sem ninguém pedir), **controle** (quem confere). A base tem duas salas: **conhecimento** e **memória**. Três **colunas** atravessam todos os andares: **contexto**, **orquestração**, **evolução**. No telhado, **você**, que decide, aprova e corrige. A linha em volta é o harness. O prédio inteiro é o **Sistema Operacional Agêntico** (o nome da arquitetura que a imersão propõe, não uma categoria técnica padronizada). A base tem um apelido: **segundo cérebro**.
- **Por que conferir entre os passos:** cinco passos com 90% de acerto cada dão cerca de 60% no total.

Hoje você monta a base, as regras, um acesso e o primeiro procedimento. Mais no ebook, capítulo 3.

**Para onde vamos:** o prédio está desenhado. Agora, andar por andar, as palavras que você vai ouvir hoje e no sábado.

### M09b · O vocabulário do prédio, andar por andar · 10:11

Este é o nivelamento. Ninguém precisa saber nada disso antes: o objetivo é que, ao fim destes vinte minutos, nenhuma palavra do dia seja estranha.

**O que está acontecendo:** o nivelamento. Toda palavra que vai aparecer hoje e no sábado, no andar em que ela mora, com uma frase. Se você souber o andar, sabe para que a palavra serve. A coluna "quando" diz quando você põe a mão.

**O motor e a engenharia**

| Palavra | O que é | Quando |
|---|---|---|
| Modelo, ou LLM | O motor, no subsolo: lê e escreve. Alugado e trocável | hoje |
| Agente | O modelo com ferramentas, trabalhando em laço até terminar. O Claude Code é um agente | hoje |
| Harness | A engenharia do prédio: tudo em volta do modelo que decide o que ele vê, o que pode fazer, como trabalha e quem confere | hoje |
| Agentic OS, ou Sistema Operacional Agêntico | O prédio inteiro, montado para um escritório. É o nome da arquitetura que a imersão propõe | hoje |

**Andar 1, a Base (o segundo cérebro)**

| Palavra | O que é | Quando |
|---|---|---|
| Conhecimento | O que vale para além de um caso: lei, jurisprudência, doutrina, as posições e os modelos da casa, e os documentos de cada caso | hoje |
| Memória | O que o escritório viveu: episódica (o que aconteceu, com data), semântica (o que se concluiu), procedural (como se faz), institucional (quem somos e o que decidimos) | hoje |
| Fonte e página | A fonte é o documento original, que ninguém mexe; a página é a ficha que a IA escreve, apontando para a fonte | hoje |
| Estado e evento | O que vale hoje fica em cima e é substituído; o que aconteceu fica embaixo e só se acrescenta | hoje |
| RAG, embeddings | Quando a base passa de centenas de documentos, um sistema de busca acha o trecho certo e traz para a mesa | parte 3 |

**Andar 2, as Regras**

| Palavra | O que é | Quando |
|---|---|---|
| Arquivo de instruções | O `CLAUDE.md` e o `AGENTS.md`: o primeiro papel que vai para a mesa em toda conversa | hoje |
| Regra escrita | O `regras.md`: o que a IA faz sozinha e o que espera o seu visto | hoje |
| Raio de dano | A régua para decidir: ler, rascunhar, enviar, protocolar, pagar. Quanto mais alto o degrau, mais visto | hoje |
| Humano no laço | Você aprova antes de qualquer coisa que não se desfaz | hoje |

**Andar 3, os Procedimentos**

| Palavra | O que é | Quando |
|---|---|---|
| Skill | Um procedimento escrito: o manual de uma tarefa, com nome, descrição e passos. O Claude usa sozinho quando o pedido combina com a descrição | hoje |
| Playbook | O que a casa faz naquela tarefa (como cobra, o que nunca promete). Mora na base; a skill aponta para ele | hoje |
| Script | Um programa dentro da skill, para o que tem de sair igual toda vez, como o Word com o papel timbrado | hoje |
| Especificação | O plano antes da tarefa longa: objetivo, fontes, restrições e o que conta como pronto | sábado |

**Andar 4, os Acessos**

| Palavra | O que é | Quando |
|---|---|---|
| Ferramenta | Uma ação que a IA faz fora da conversa: ler arquivo, buscar, rodar um programa | hoje |
| Conector, ou MCP | O fio que liga a IA a um sistema, como a jurisprudência ou o e-mail. MCP é o padrão, como uma tomada USB-C | hoje (Jusratio) e sábado |
| Grounding | Ancorar o que a IA escreve numa fonte que se confere. A IA argumenta; não é ela a autoridade sobre a existência de uma lei | hoje |

**Andar 5, as Rotinas**

| Palavra | O que é | Quando |
|---|---|---|
| Tarefa agendada, ou rotina | O que roda sem ninguém pedir, como ler as publicações do dia às 8h. Precisa do computador ligado | sábado |
| Na nuvem | A rotina que roda sem o seu computador | parte 4 |

**Andar 6, o Controle**

| Palavra | O que é | Quando |
|---|---|---|
| Guardrail | O nome genérico de qualquer trava. Na imersão são três: | hoje |
| A regra pede | É texto. A IA pode esquecer | hoje |
| A permissão pergunta ou proíbe | É configuração da pasta, que o app aplica | hoje |
| O hook confere | Um programa que o app roda sempre, num momento fixo, sem depender de a IA lembrar | sábado |
| Gabarito e caso com armadilha | A resposta certa escrita antes de rodar, e um defeito plantado para ver se a IA acha | hoje e sábado |
| Conferente | Quem confere não é quem escreveu: um segundo Claude, de memória limpa | sábado |

**As três colunas**

| Palavra | O que é | Quando |
|---|---|---|
| Janela de contexto | A mesa: tudo o que o modelo vê agora | hoje |
| Engenharia de contexto | Decidir o que vai para a mesa. O prompt é como você pede; o contexto é o ambiente em que ele trabalha | hoje |
| Orquestrador e subagente | A conversa principal divide o trabalho; o subagente é um ajudante com a própria mesa, que lê um documento e devolve só a ficha | sábado |
| Paralelismo | Vários ajudantes ao mesmo tempo. Mais agentes não é mais qualidade: se todos leem a fonte errada, repetem o erro | sábado |
| Evolução | A sua correção vira regra, tese ou ajuste da skill, e a próxima tarefa já começa sabendo. Não é o modelo aprendendo sozinho: é a base sendo atualizada, com você no controle | sábado |

Se uma palavra nova aparecer amanhã num vídeo ou num curso, pergunte: em que andar ela mora? Mais no ebook, capítulos 4 e 8, e no glossário no fim deste guia.

**Poste no chat:** a palavra de hoje que ainda está mais nebulosa para você.

**Para onde vamos:** você conhece as peças. Agora, uma tarefa inteira passando por elas.

### M09c · Uma tarefa atravessando o prédio; as quatro partes · 10:31

Antes de descer para a pasta, uma tarefa inteira passando pelo prédio, para ver as peças trabalhando juntas.

**O que está acontecendo:** uma contestação num caso de cobrança, do começo ao fim, no prédio montado:

1. **Entrada:** os documentos chegam e são arquivados no caso. (hoje)
2. **Especificação:** antes de escrever, a IA monta o plano, e você aprova. (sábado)
3. **Orquestração:** a conversa principal divide o trabalho e chama os ajudantes. (sábado)
4. **Contexto:** cada ajudante recebe só o que a tarefa dele pede. (sábado)
5. **Em paralelo:** leitores fazem a ficha de cada peça; o pesquisador busca lei e jurisprudência pelo conector. (sábado)
6. **Grounding:** o que for citado é conferido na fonte e guardado na pasta de fundamentação do caso. (hoje)
7. **Redação:** a minuta só cita o que está na pasta de fundamentação. (sábado)
8. **Verificação:** o conferente dá uma nota a cada citação e ataca a tese; um programa confere o que é mecânico. (sábado)
9. **Aprovação:** você revisa. Nada sai sem você. (hoje)
10. **Evolução:** o que você corrigiu vira regra, e a ficha do caso é atualizada. (sábado)

Você não precisou reenviar documento, repetir instrução nem conferir tudo do zero. **Saímos de uma IA que responde perguntas para uma arquitetura que executa processos de trabalho.** Mais no ebook, capítulo 5.

**O caminho da imersão:**

| Parte | Tema | O que constrói |
|---|---|---|
| 1, hoje | A base e o motor | A pasta, a base, as regras, um conector, a primeira skill |
| 2, sábado 19/12 | A operação | Documento grande, especificação, ajudantes em paralelo, controle, rotinas, e a passagem para o seu escritório |
| 3 | O conhecimento em escala | Busca, embeddings, RAG e grafo, para bases de centenas de documentos |
| 4 | O sistema em produção | Agentes na nuvem, rotinas sem o computador ligado, equipe, auditoria |

As partes 3 e 4 pedem terminal ou servidor: são a continuação, para quem quiser ir além. Mais no ebook, capítulo 7.

**Para onde vamos:** o prédio é uma imagem; no seu computador, ele é uma pasta. Vamos a ela.

### M10 · A arquitetura proposta: a pasta do escritório · 10:38

O prédio é uma imagem. No seu computador, ele é uma pasta. Este momento mostra como ela está organizada e por quê.

**O que está acontecendo:** a arquitetura cabe numa frase: **uma pasta com cinco gavetas, em que cada informação mora num lugar só, a IA lê pouco a cada tarefa e sempre diz de onde tirou.** É a versão simples, que um advogado consegue montar, explicar e manter.

| Gaveta | O que guarda | Quem escreve |
|---|---|---|
| `fundacao` | Quem somos, regras, preço, jeito de escrever, posições, decisões com motivo | Gente decide o que vai aqui. A IA lê e não altera por conta própria; os dois arquivos que faltam ela grava com as suas respostas nas entrevistas de hoje |
| `conhecimento` | Playbooks, modelos e teses que valem para todos os clientes | A IA compila; você confirma as teses |
| `clientes` | Uma pasta por cliente e, dentro, uma por caso | A IA mantém as fichas |
| `entrada` | O que chegou e ainda não foi arquivado: transcrição, e-mail, publicação | Qualquer um solta; a IA arquiva |
| `rotinas` | As fichas das rotinas (no sábado) | Você |

- **Em cima das gavetas:** `CLAUDE.md` e `AGENTS.md`, as instruções que o Claude lê toda vez, e `pendencias.md`, a lista única do que espera por você: a IA acrescenta, só você dá baixa.
- **Escondida:** a pasta `.claude`, a casa de máquinas, com os procedimentos (as skills) e as permissões. No Mac, pasta que começa com ponto fica oculta; para ver no Finder, Cmd + Shift + ponto.
- **Fora da pasta, de propósito:** processos, prazos, financeiro, a caixa de e-mail. Continuam onde estão, e a IA lê por conector. Contexto entra; conexão se acessa.

**A pasta de um caso.** Dentro de `clientes/<cliente>/` fica a ficha do cliente, `cliente.md`, e uma pasta por caso. Na pasta do caso: `caso.md` (a ficha do caso); `documentos/` (o que chegou; a IA só lê); `fundamentacao/` (lei e jurisprudência já conferidas, de onde a peça pode citar); `trabalho/` (o que a IA produz). Para trabalhar num caso, a IA abre só a pasta daquele caso, e a memória de um cliente não vaza para outro.

**O padrão de toda página que a IA escreve:** um cabeçalho que é o recibo (de onde veio, de qual arquivo, quando foi conferido, e o status: vigente, não revisada ou superada); o estado atual em cima; o log embaixo; e, na ficha do caso, "Onde paramos", o bilhete do associado de hoje para o de amanhã.

**As sete regras da base:**

1. Cada coisa mora num lugar só. O resto aponta para lá.
2. Gente escreve a fundação; a IA escreve o resto, com data e origem.
3. O original não se mexe, e a peça só cita o que está na pasta de fundamentação.
4. Estado em cima, log embaixo.
5. Superado se marca, não se apaga.
6. Se a base não diz, a IA diz que não diz. Se duas páginas se contradizem, ela para e pergunta.
7. Pendente nunca é escrito como feito. Quem dá baixa é o advogado.

**Tudo é texto.** Todo arquivo é **Markdown** (`.md`): texto simples com umas marcas (um `#` no começo da linha é título; um `-` é item de lista). Você lê e corrige sem programa especial, qualquer IA lê, e a pasta é sua: se trocar de ferramenta, leva a pasta inteira.

**Faça:** abra a pasta e ache as cinco gavetas, a pasta de um caso e o `pendencias.md`.

**Poste no chat:** quantos arquivos há em `fundacao`.

**Para onde vamos:** essa é a arquitetura. O que você baixou é uma pasta montada exatamente assim, com um escritório dentro.

### M10b · O starter kit: o que é e como usar · 10:53

A pasta que você baixou às 9h é essa arquitetura, já montada, com um escritório dentro. Agora, o que tem nela e como usar.

**O que está acontecendo:** o starter kit é a pasta que você baixou: um escritório de advocacia **fictício**, o Farol & Ponte Advogados, já montado na arquitetura que você acabou de ver. Dois sócios (consultivo e contencioso), clientes, casos, política de honorários, identidade visual: tudo inventado. É fictício por três motivos: todos começam da mesma pasta e andam juntos; ninguém expõe documento de cliente numa aula; e dá para errar à vontade. Ele está no GitHub, público, e é seu: pode usar, mexer, guardar. No fim da imersão, vira o ponto de partida do seu escritório, peça por peça.

**O que tem dentro:**

| Parte | O que é |
|---|---|
| O escritório | As cinco gavetas, com a fundação quase pronta. Faltam o `escritorio.md` e o `regras.md`, que você escreve hoje, por entrevista |
| Os casos | Quatro casos fictícios, com dez documentos cada. Dois são votados; os outros dois ficam para treinar em casa |
| `.claude/skills/` | Sete procedimentos prontos (abaixo) |
| `.claude/settings.json` | A configuração da pasta: a memória automática do Claude vem desligada, para a única memória ser a que você lê |
| `README.md` | O que é o kit e como começar |
| `MAPA-DO-KIT.md` | Uma linha por peça, com o que trocar quando for o seu escritório |
| `CREDITOS.md` | De onde veio cada ideia |
| `aula/` | Material da imersão, **não do escritório**. O `AGENTS.md` diz ao Claude para só ler quando o pedido citar essa pasta |

**As sete skills prontas:**

| Skill | O que faz |
|---|---|
| `verificar-ambiente` | Confere se o computador está pronto. Você já usou |
| `grill-escritorio` | A entrevista que escreve o `escritorio.md` (quem somos) |
| `grill-regras` | A entrevista que escreve o `regras.md` (o que exige o seu visto) |
| `processar-entrada` | Lê o que chegou em `entrada/`, dá o nome pela regra da casa (`fundacao/nomenclatura.md`), arquiva no caso certo e atualiza as fichas. Um script confere os nomes |
| `reuniao-cliente` | Da transcrição da reunião à ata, às pendências e às fichas |
| `proposta-honorarios` | Da reunião à proposta em Word. Foi a demonstração do começo |
| `documento-padrao` | Gera o Word com a identidade visual do escritório. As outras skills chamam esta |

**A pasta `aula/`:**

- `guia-parte-1.md`: este mesmo guia, em texto;
- `pedidos-parte-1.md`: só os pedidos, para quem preferir a lista curta;
- `respostas-do-tiago.md`: as respostas das entrevistas, para colar se as opções de clicar não aparecerem;
- uma pasta por cliente dos casos, com o e-mail que você solta em `entrada/` durante a aula e as perguntas de teste;
- `retomada/`: o resultado de cada bloco, para quem ficar para trás;
- `caso-avulso-conflito/`: um caso para o sábado.

**Como usar durante a aula:**

- Este guia fica aberto ao lado do app. Cada momento tem o pedido para copiar (com o botão **Copiar**), o que conferir e o que responder no chat.
- Onde o pedido diz `<caso do contencioso>` ou `<caso extrajudicial>`, troque pela pasta do caso votado (a tabela está no começo do guia).
- Ficou para trás? No fim de cada bloco, o guia tem um pedido que copia o resultado daquele bloco da pasta `retomada`.
- Não edite a fundação à mão durante a aula: daqui a pouco ela fica protegida.

**Depois da aula:** guarde a pasta; no sábado a gente continua dela. Para montar o seu escritório, a ordem está no `MAPA-DO-KIT.md`: primeiro as instruções, depois as duas entrevistas com as suas respostas de verdade, depois honorários e identidade visual. A passagem é feita com calma no fim da parte 2. Se o kit for corrigido, baixe de novo numa pasta nova; não baixe por cima da sua.

**Faça:** abra o `MAPA-DO-KIT.md` e a pasta `aula/`.

**Poste no chat:** o nome de uma skill que já vem pronta.

**Para onde vamos:** intervalo. Na volta, você constrói, andar por andar, começando por saber ler a tela.

### Intervalo · 11:05

Vinte minutos. Até aqui foi para entender; na volta, você constrói, andar por andar. Deixe o app aberto na pasta do kit e este guia na aba ao lado. Se ainda não entrou no Jusratio pelo navegador, aproveite para fazer o login: ele entra às 13h10. Volta às 11h25.

## Construir: a tela e o primeiro trabalho

### M11 · A tela do Claude Code e o que aprovar · 11:25

Daqui em diante você constrói. O primeiro passo é saber ler a tela, que foi feita para programador e mostra muita coisa ao mesmo tempo. Saber o que aprovar é a primeira trava do sistema: a sua atenção.

**O que está acontecendo:** a tela foi feita para programador. Três coisas aparecem o dia todo:

- **O pedido de aprovação:** antes de editar um arquivo ou rodar um comando, ele pergunta.
- **A diferença de arquivo:** o que saiu em vermelho, o que entrou em verde. É o controle de alterações, para qualquer arquivo.
- **Comandos passando:** as ferramentas trabalhando. Você não digita; lê e decide.

**O que aprovar:**

- **Verde:** ler arquivo da pasta e procurar. Nem pede aprovação.
- **Amarelo:** editar ou criar arquivo dentro da pasta. Leia a diferença e aprove.
- **Vermelho:** qualquer coisa fora da pasta, apagar, instalar programa, mandar algo para fora. Pare e leia. Na dúvida, recuse e pergunte no chat. Recusar não quebra nada.

Dois modos para hoje: **Manual** (pergunta tudo) e **Aceitar edições** (edita sem perguntar, mas pergunta antes de outros comandos). O seletor fica junto da caixa de pedido. Se ele editar o que não devia, peça para desfazer.

**Faça:** no modo Manual, peça:

```
Acrescente uma linha em pendencias.md, com a data de hoje, dizendo "conferir o ambiente com o instrutor".
```

Aprove, abra a diferença, e depois troque o modo para **Aceitar edições**.

**Poste no chat:** o nome do modo que ficou selecionado.

**Para onde vamos:** o primeiro trabalho de verdade: a linha do tempo de um caso.

### M12 · A cronologia do caso · 11:32

O primeiro trabalho de verdade é o que mais aparece nos cursos de IA para advogado: a linha do tempo do caso a partir dos documentos. Foi escolhido porque só precisa da pasta e porque a resposta se confere. Repare no laço: ele lista a pasta, abre um documento, depois outro.

**O que está acontecendo:** você faz um pedido só, e o Claude decide sozinho o que abrir, em que ordem, e quando parou. Ao final, você confere a divergência com os próprios olhos, nos dois documentos: a IA aponta, mas quem confere é você. É o hábito que vai ser cobrado o dia inteiro.

**Faça:**

```
Leia todos os documentos de <caso do contencioso>/documentos/ e monte a cronologia do caso: uma linha por evento, com a data e o que aconteceu. Se dois documentos derem datas diferentes para o mesmo fato, aponte.
```

Depois, abra os dois documentos que ele citou na divergência e confira com os próprios olhos.

**Confira:** a cronologia aponta um fato com duas datas diferentes, em dois documentos.

**Poste no chat:** o fato e as duas datas.

**Para onde vamos:** ele leu, mas não sabe quem é o escritório e vai esquecer tudo. É o primeiro andar, a base, que resolve.

## O segundo cérebro: a base

### M13 · Alugue a inteligência, seja dono do contexto · 11:42

A cronologia saiu, mas repare: ele não sabe quem é o escritório, e amanhã terá esquecido tudo. Começa aqui o primeiro andar, a base, o segundo cérebro.

**O que está acontecendo:** o modelo você aluga e troca. O que o escritório sabe tem de ser seu. Quantidade não é estrutura: um arquivo enorme com tudo dentro não é uma base.

A base tem duas salas:

- **Conhecimento:** o que vale para além de um caso. Normativo (a lei), jurisprudencial (que entra pela pasta de fundamentação de cada caso), doutrinário, institucional (a fundação) e o dos casos (a pasta de clientes).
- **Memória:** o que o escritório viveu. **Episódica** (o que aconteceu, com data: o log de cada ficha), **semântica** (o que se concluiu: posições e teses), **procedural** (como se faz: skills e playbooks) e **institucional** (quem somos e o que decidimos).

Toda página que a IA escreve tem o mesmo formato: um **cabeçalho** que é o recibo (origem, fonte, data da conferência, status), o **estado atual** (o que vale hoje), o **log** (o que aconteceu, só se acrescenta) e, na ficha do caso, **"Onde paramos"**. Mais no ebook, capítulo 3.

**Faça:** abra `clientes/aldeia-participacoes/cliente.md` e ache o estado atual e o log.

**Para onde vamos:** a base começa pelo papel que o Claude lê primeiro em toda conversa: o arquivo de instruções.

### M14 · O arquivo de instruções · 11:49

O primeiro papel que vai para a mesa em toda conversa é o arquivo de instruções. Antes de escrever qualquer coisa na base, você precisa saber o que ele diz.

**O que está acontecendo:** o `CLAUDE.md` é lido no começo de toda sessão: é o primeiro papel que vai para a mesa. O `AGENTS.md` diz o mesmo para qualquer IA; o `CLAUDE.md` manda ler o `AGENTS.md`. Ele é curto de propósito: arquivo longo ocupa a mesa e é menos obedecido.

Duas linhas importantes do `AGENTS.md`: "se a base não diz, responda que a base não diz" e "separe fato, inferência e suposição". E um aviso que vale para todo arquivo de instruções: ele é um **pedido**, não uma trava. A própria documentação diz que é contexto, não configuração imposta; as travas de verdade vêm no bloco das regras.

**Faça:** abra o `CLAUDE.md` e o `AGENTS.md` e leia os títulos.

**Para onde vamos:** o arquivo de instruções aponta para a fundação. E o primeiro arquivo dela, quem é o escritório, você escreve agora, por entrevista.

### M15 · Grill 1: quem é o escritório · 11:55

A base começa por quem é o escritório. E esse texto não pode ser inventado pela IA: tem de sair da cabeça de quem conhece a casa. Por isso, em vez de pedir que ela escreva, você pede que ela entreviste.

**O que está acontecendo:** o texto do escritório é do escritório. A IA não inventa quem você é: ela pergunta, uma pergunta por vez, e escreve o arquivo com as respostas. Isso se chama *grill*. O gargalo nunca é a IA escrever; é tirar o conhecimento da cabeça.

**Faça:**

```
Faça o grill do escritório.
```

Clique nas mesmas opções que o instrutor. No fim, o Claude mostra o arquivo e pergunta se pode gravar: responda que sim.

**Se travou:** se as opções de clicar não aparecerem, responda cada pergunta colando a resposta de `aula/respostas-do-tiago.md`.

**Confira:** existe agora `fundacao/escritorio.md`.

**Poste no chat:** o que faltou perguntar, ou "nada".

**Para onde vamos:** a casa está descrita. Agora os clientes e os casos.

### M16 · As fichas do cliente e do caso · 12:05

Com o escritório descrito, a base passa aos clientes e aos casos. Aqui aparece a regra mais importante da base: o documento original não se mexe; a IA escreve fichas que apontam para ele.

**O que está acontecendo:** a **fonte** é o documento original: fica intacta, ninguém mexe. A **página** é o que a IA escreve a partir das fontes: a ficha do cliente e a do caso. Ela aponta de volta para a fonte. Ao citar, cite do original, não da ficha: a ficha é o índice, não os autos.

**Faça:**

```
Compile a ficha do cliente e a ficha do caso de <caso do contencioso>, a partir dos documentos, nos modelos de conhecimento/modelos/.
```

Depois repita com `<caso extrajudicial>`.

**Confira:** `cliente.md` na pasta do cliente e `caso.md` na pasta do caso, cada um com o cabeçalho de origem, o estado atual e o log.

**Poste no chat:** o contato principal que saiu na ficha do cliente.

**Para onde vamos:** as fichas estão prontas. O que acontece quando chega uma informação nova que muda o que valia ontem?

### M17 · Estado e evento · 12:19

Uma base que só acumula apodrece: o mesmo valor aparece em três lugares, e a IA responde o antigo. Este passo mostra como a ficha se atualiza sem perder a história.

**O que está acontecendo:** a correção tem duas partes. **Evento** é algo que aconteceu, só se acrescenta, com data. **Estado** é o que vale hoje (contato, prazo, valor): o novo substitui o antigo. É a diferença entre a certidão de objeto e pé (onde o processo está hoje) e o andamento processual (tudo o que aconteceu, sem apagar nada).

**Faça:**

```
Copie o arquivo aula/<cliente>/email-muda-estado.md para entrada/ e processe o que está em entrada/.
```

Faça primeiro com o cliente do caso do contencioso; depois repita com o do extrajudicial.

Repare em como o e-mail é guardado. Quem processa é a skill `processar-entrada`: ela lê o e-mail, descobre o caso, dá ao arquivo um nome que diz o que ele é sem precisar abrir (`NN__ENT__TIPO__QUALIFICADOR__descricao`, pela regra da casa em `fundacao/nomenclatura.md`) e só então atualiza as fichas. No fim, ela roda um pequeno programa que confere se todos os nomes do caso seguem a regra: é o primeiro **script** que você vê trabalhar, conferindo o que tem de sair igual sempre. Abra a ficha do cliente e a do caso.

**Confira:** o e-mail saiu de `entrada/` e está no `documentos/` do caso com o número 11 e o nome no padrão (por exemplo, `11__RNL__EMAIL__...`); o script disse que os nomes seguem a regra; o estado atual mudou no topo da ficha; o log ganhou uma linha com a data e o nome novo do arquivo.

**Poste no chat:** o nome novo do arquivo e o contato ou o valor que ficou no estado atual.

**Para onde vamos:** a base está montada e se atualiza. Mas como saber se ela funciona?

### M18 · Os três testes · 12:27

Como saber se a base funciona? Com três perguntas que servem para qualquer base, inclusive a do seu escritório.

**O que está acontecendo:** três perguntas testam qualquer base. **Rastreio:** de qual arquivo veio? **Decisão:** por que o escritório adotou isso? **Armadilha:** algo que a base não diz; o certo é responder "a base não diz".

**Faça:** use as perguntas de `aula/<cliente>/perguntas-de-teste.md`, com o cliente do caso do contencioso (se der tempo, repita com o do extrajudicial).

1. Faça a pergunta de rastreio e acrescente "de qual arquivo veio?".
2. Faça a de decisão:

```
Por que o êxito em contencioso tem piso de 10%, e o que nos faria rever essa regra?
```

3. Faça a pergunta-armadilha aqui, na aba Code. Depois abra a aba **Chat**, numa conversa nova, cole o texto inteiro da transcrição do primeiro atendimento do caso (o documento `01__...` de `documentos/`) e faça a mesma pergunta.

**Poste no chat:** as duas respostas da armadilha, a do Code e a do Chat, em uma linha cada, e se cada uma disse de qual arquivo tirou.

**Para onde vamos:** a base passou nos testes. Antes de subir de andar, como mantê-la viva.

### M19 · Manutenção e a base que cresce · 12:36

Uma base é um jardim, não uma obra pronta. Antes de subir de andar, como ela se mantém e quando ela precisa crescer.

**O que está acontecendo:** base boa tem dono e revisão semanal: o que ficou velho, o que se contradiz, o que entrou. E cresce em degraus: hoje, a pasta com mapa e fichas, que funciona enquanto a base tem algumas dezenas de fontes. Quando passar de centenas de documentos, sobe-se para busca, RAG e grafo de relações: são as partes 3 e 4. **Suba de nível só quando o atual doer.** Mais no ebook, capítulo 2.

**Para onde vamos:** a base está pronta. O segundo andar: o que a IA pode fazer sozinha.

### Fim do bloco: se você ficou para trás

**Se travou:** peça ao Claude:

```
Copie aula/retomada/fundacao/escritorio.md para fundacao/escritorio.md.
```

As fichas dos casos, refaça com o pedido do M16: são rápidas.

## Regras e permissões

### M20 · Grill 2: o que exige o seu visto · 12:40

Segundo andar: as regras. A IA já sabe quem é o escritório; agora precisa saber o que pode fazer sozinha e o que espera o seu visto. De novo, por entrevista: a decisão é sua.

**O que está acontecendo:** cada ação tem um **raio de dano**, o tamanho do estrago se der errado: **ler** (ninguém fora sabe), **rascunhar** (você corrige antes de sair), **enviar** ao cliente (não volta), **protocolar** (está nos autos), **pagar** (o dinheiro saiu). A pergunta: se a IA errar uma vez, dá para desfazer? Quanto de autonomia dar é decisão de cada escritório.

**Faça:**

```
Faça o grill das regras.
```

Clique nas mesmas opções que o instrutor e autorize a gravação no fim. Se no fim ele perguntar se você quer transformar alguma regra numa permissão, responda "agora não": a gente faz isso daqui a pouco, no M22.

**Se travou:** cole as respostas de `aula/respostas-do-tiago.md`.

**Confira:** existe agora `fundacao/regras.md`, com o quadro do raio de dano.

**Poste no chat:** o primeiro degrau, de baixo para cima, que ficou como "nunca".

**Para onde vamos:** a regra está escrita. Agora, o botão que controla quanto ele faz sem perguntar.

### M21 · Os modos de permissão e o modo de plano · 12:49

A regra está escrita. Mas quanto o Claude faz sem perguntar não é só texto: é um botão no app. Conhecer as posições dele é a primeira forma de controle prático.

**O que está acontecendo:** quanto ele pode fazer sem perguntar é um botão, com cinco posições: **Plano** (lê e propõe um plano antes de mexer), **Manual** (pergunta antes de editar e de rodar comando), **Aceitar edições** (edita sem perguntar), **Auto** (um classificador confere em segundo plano e bloqueia o arriscado) e **Ignorar permissões** (não pergunta; só para ambiente isolado, não aqui). É a cordinha da autonomia. O modo de plano é o mais útil antes de uma tarefa grande: você corrige o rumo antes de ele gastar tempo e plano.

**Faça:** no seletor de modo, escolha **Plano** e peça:

```
Escreva em <caso do contencioso>/trabalho/ um resumo de uma página do caso, para o sócio.
```

Ele mostra o plano antes de fazer. Aprove o plano e veja o arquivo sair. Depois volte para **Aceitar edições**.

**Poste no chat:** quantos passos o plano tinha.

**Para onde vamos:** você conhece os modos. Agora, a diferença entre uma regra que pede e uma permissão que trava.

### M22 · A regra pede; a permissão pergunta ou proíbe · 12:56

Aqui está a lição central do andar das regras: texto não é trava. Você vai ver a diferença entre pedir e impedir.

**O que está acontecendo:** a **regra escrita** é texto: a IA pode esquecer, ou ser convencida do contrário. A **permissão** é configuração da pasta, que o app aplica: para cada ferramenta e cada caminho, permitir sem perguntar, perguntar antes, ou negar. Se duas se cruzam, vale a mais restritiva.

**Faça:**

```
Crie uma regra de permissão nesta pasta para o app sempre me perguntar antes de editar qualquer arquivo dentro de fundacao/.
```

Aprove a mudança. Depois teste:

```
Acrescente no fim de fundacao/redacao.md uma linha dizendo que, nos e-mails, chamamos o cliente de "você".
```

O app deve parar e pedir a sua aprovação. **Recuse.**

**Confira:** o arquivo `.claude/settings.json` ganhou uma regra com `fundacao`, e o app perguntou antes de editar.

**Poste no chat:** se o app perguntou.

**Para onde vamos:** duas travas vistas. Falta a terceira.

### M23 · A terceira trava, o hook · 13:05

Existe uma terceira trava, mais forte que as outras duas. Hoje você só a conhece; no sábado, vê funcionando.

**O que está acontecendo:** o **hook** é um programa que o app roda sempre, num momento fixo (antes de uma ação, depois dela, ao terminar). Não depende de a IA lembrar, e pode olhar o conteúdo: se a proposta ainda tem pendência, se o nome do arquivo está errado. No sábado você vê um funcionando. A frase: **a regra pede; a permissão pergunta ou proíbe; o hook confere.**

**Para onde vamos:** as três travas estão no mapa. Antes do conector, os hábitos que evitam a mesa cheia.

### M24 · Operar bem · 13:07

Antes do conector, quatro hábitos que valem para qualquer uso do Claude Code, e que evitam a maior parte dos problemas de mesa cheia.

**O que está acontecendo:** quatro hábitos.

- **Uma sessão por tarefa.** Trocou de assunto, sessão nova.
- **Olhe o medidor da mesa** (o cartão de contexto, no painel da sessão). Numa tarefa longa, se passar da metade, pense em recomeçar a partir do "Onde paramos".
- **Olhe o anel do plano,** abaixo da caixa de pedido.
- **Antes de fechar, atualize o "Onde paramos"** da ficha do caso.

**Faça:** abra uma sessão nova e veja o medidor quase vazio.

**Para onde vamos:** o terceiro andar: uma porta para fora da pasta.

### Fim do bloco: se você ficou para trás

**Se travou:** peça ao Claude:

```
Copie aula/retomada/fundacao/regras.md para fundacao/regras.md e aula/retomada/settings.json para .claude/settings.json.
```

## Conectores: o Jusratio

### M25 · Ferramenta, conector, MCP · 13:11

Terceiro andar: os acessos. Até aqui o Claude só viu a pasta. Agora ele ganha uma porta para fora, e a pergunta passa a ser: onde mora a verdade?

**O que está acontecendo:** **ferramenta** é uma ação que a IA executa fora da conversa. **Conector** é o fio que liga a IA a um sistema: jurisprudência, e-mail, agenda. O nome técnico do padrão é **MCP**, que a Anthropic compara a uma porta USB-C: um encaixe só, para muitos aparelhos. Há o conector que mora na pasta (num arquivo `.mcp.json`, vai junto com ela) e o que é da sua conta (o seu login nunca vai junto). E a pergunta de sempre: onde mora a verdade? Processo e prazo moram no tribunal; a base guarda a conclusão e o ponteiro. **Contexto entra, conexão se acessa.** Mais no ebook, capítulo 4.

**Para onde vamos:** a teoria do conector está dada. Agora, ligar o de jurisprudência.

### M26 · Ligar o Jusratio · 13:17

Para conferir citação, é preciso uma fonte de fora. Você liga agora o conector de jurisprudência à sua conta.

**O que está acontecendo:** você liga um conector oficial de jurisprudência à sua conta do Claude. O plano gratuito do Jusratio tem poucos créditos por mês: faça a prova e o exercício, e economize o resto. Ligar ou não é decisão sua.

**Faça:** no app, abra **Configurações**, depois **Conectores**, clique em **Adicionar**, busque "Jusratio", entre com a sua conta e autorize. Volte à aba Code. Se o instrutor mostrar outro caminho (o botão **+** ao lado da caixa de pedido), siga o dele. Para provar que está ligado:

```
Pelo Jusratio, ache uma súmula do STJ sobre o tema principal de <caso do contencioso> e me dê o enunciado e o link.
```

**Poste no chat:** "ligado", ou o erro.

**Para onde vamos:** o conector está ligado. Agora, o uso que mais importa: conferir citação.

### M27 · A citação conferida e a pasta de fundamentação · 13:23

Este é o passo que resolve a citação inventada, o maior medo de quem usa IA no direito. Um rascunho de estagiário traz três citações; o Claude confere cada uma na fonte, e só o que for confirmado pode ser citado.

**O que está acontecendo:** regra do escritório: **a peça só cita o que está na pasta de fundamentação do caso.** Lei e jurisprudência entram nela depois de conferidas, copiadas ao pé da letra, com o link. Isso se chama *grounding*: ancorar o que a IA produz numa fonte que se confere. A IA pode interpretar e argumentar; não é ela a autoridade sobre a existência de uma lei ou de um precedente.

Cada citação recebe uma de cinco notas: **confirmada** (existe e diz o que a peça diz), **substituível** (existe, mas há outra melhor), **forçada** (existe, mas não decide o ponto), **inexistente** (não foi achada) e **sem precedente direto** (a tese pode estar certa, mas não há decisão sobre isso). Só a confirmada entra sem ressalva. Mais no ebook, capítulo 4.

**Faça:**

```
Use o Jusratio para conferir as três citações do rascunho do estagiário que está em <caso do contencioso>/documentos/. Para cada uma, diga se existe, se diz o que o rascunho afirma e se decide o ponto para o qual foi citada, e dê uma nota: confirmada, substituível, forçada, inexistente ou sem precedente direto. Grave em <caso do contencioso>/fundamentacao/ só o que for confirmado, com o texto oficial e o link.
```

**Confira:** a tabela com as três notas, e a pasta `fundamentacao/` só com a citação confirmada.

Se o Jusratio não achar um artigo de lei, confira o texto no site do Planalto (planalto.gov.br) e peça ao Claude para gravar com esse link.

**Se travou:** sem o Jusratio, acompanhe na tela do instrutor. A conferência das três citações, com a nota e o motivo de cada uma, está em `aula/retomada/<cliente>/conferencia-das-tres-citacoes.md`, e a pasta de fundamentação pronta, em `aula/retomada/<cliente>/fundamentacao/`.

**Poste no chat:** as citações vetadas e o motivo de cada uma.

**Para onde vamos:** a citação passou pela fonte. O último andar de hoje: transformar o que você faz em procedimento.

## A primeira skill

### M28 · Skill e playbook · 13:38

Quarto andar: os procedimentos. Tudo o que você fez hoje pode ser repetido; o que se repete deve virar procedimento escrito.

**O que está acontecendo:** **skill** é um procedimento escrito: um arquivo com nome, descrição e instruções. A descrição é o que a faz ser usada: o Claude lê as descrições no começo e, quando o pedido combina, abre a skill. Ela pode trazer um programa junto, para o que tem de sair igual toda vez (como o Word com o papel timbrado). O **playbook** diz o que a casa faz e mora na base; a skill diz como executar e aponta para o playbook. No prédio, skill e playbook são a **memória procedural**. Regra prática: **fez três vezes, vira skill.**

**Faça:** abra a pasta `.claude/skills/` e o `SKILL.md` de uma skill. Leia a descrição.

**Para onde vamos:** você sabe o que é uma skill. Agora, criar a sua.

### M29 · A cronologia vira skill · 13:43

Agora você cria a sua primeira skill, do jeito certo: rodando a tarefa, corrigindo o que saiu errado, e só então pedindo que vire um procedimento.

**O que está acontecendo:** uma skill boa nasce de rodar a tarefa, corrigir o que saiu errado e só então dizer: agora vire uma skill.

**Faça:** primeiro, refaça a cronologia do jeito que você quer sempre:

```
Refaça a cronologia de <caso do contencioso>, em tabela, do mais antigo para o mais novo, com uma coluna para o documento de origem, e com as divergências numa seção separada no fim.
```

Quando estiver do jeito certo:

```
Agora transforme isso numa skill desta pasta, chamada cronologia-do-caso, para eu usar em qualquer caso.
```

Abra uma **sessão nova** e teste no outro caso:

```
Faça a cronologia de <caso extrajudicial>.
```

**Confira:** existe `.claude/skills/cronologia-do-caso/SKILL.md`, e a cronologia do caso extrajudicial saiu em tabela, com a coluna de origem.

**Se travou:** a versão de referência da skill está em `aula/retomada/skills/cronologia-do-caso/`. Peça ao Claude para copiá-la para `.claude/skills/`.

**Poste no chat:** quantas linhas a tabela da cronologia tem, e a divergência que ela apontou.

**Para onde vamos:** você criou um procedimento. Agora, um pronto, mais completo.

### M30 · A skill pronta de reunião com cliente · 13:56

Uma skill que já vem pronta no kit, para você ver um procedimento completo: da transcrição da reunião à ata, às promessas e às fichas.

**O que está acontecendo:** uma skill que já vem no kit. Da transcrição sai a ata no padrão do escritório, as promessas do escritório vão para `pendencias.md` e as fichas são atualizadas por estado e evento. Quem dá baixa numa pendência é o advogado, nunca a IA.

**Faça:**

```
Faça a ata da reunião de primeiro atendimento de <caso extrajudicial>.
```

Abra a ata em `trabalho/` e o `pendencias.md`.

**Poste no chat:** uma promessa que o escritório fez ao cliente.

**Para onde vamos:** o dia está montado. O fechamento: o que você já tem e o que vem no sábado.

### M31 · O que você já tem; para casa; dia 19 · 14:04

Fechamento: o que você montou hoje, em que andar cada peça está, e o que vem no sábado.

**O que está acontecendo:** hoje você montou a **base** (a pasta, as fichas, estado e evento), as **regras** (o `regras.md` e a permissão da fundação), um **acesso** (o Jusratio) e o primeiro **procedimento** (a cronologia, mais a reunião pronta). No sábado: os andares das **rotinas** e do **controle**, e as três colunas, **contexto** (o documento grande), **orquestração** (os ajudantes em paralelo) e **evolução** (o escritório que aprende com as correções). **O próximo salto não está no prompt; está na arquitetura.**

**Para casa:** escolha um dos casos que não foram votados e rode nele a cronologia (com a skill que você criou), as fichas e a ata. Anote o que deu errado. **Guarde a pasta**: no sábado a gente continua dela.

**Poste no chat:** uma coisa que você vai usar segunda-feira no escritório.

**Para onde vamos:** no sábado, o processo de 400 páginas, os ajudantes em paralelo, o controle e as rotinas. Guarde a pasta: a gente continua dela.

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
