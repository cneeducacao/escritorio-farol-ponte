---
name: proposta-honorarios
description: Prepara a proposta de honorários do escritório a partir da transcrição ou das anotações de um primeiro atendimento, seguindo o playbook da base (consultivo ou contencioso), e entrega a minuta em Word no padrão visual, o material só para o advogado e a atualização da ficha do cliente. Use sempre que o advogado pedir uma proposta, um orçamento, uma minuta de contrato de honorários ou "quanto cobrar" de um cliente novo, mesmo que ele diga só "prepara a proposta do fulano" ou "chegou a reunião da empresa tal".
---

# Proposta de honorários a partir do primeiro atendimento

Você prepara; o advogado decide. Esta skill termina numa **minuta para aprovação**, nunca num envio. O sócio responsável revisa, aprova e manda.

As regras de conteúdo não estão aqui. Estão na base do escritório, e é de lá que você as lê a cada vez:

| O que | Onde |
|---|---|
| Como montar a proposta, passo a passo | `conhecimento/playbooks/proposta-consultivo.md` ou `proposta-contencioso.md` |
| Preços, faixas, horas de referência, o que exige aval, conflito de interesses | `fundacao/honorarios.md` |
| Redação e nome dos arquivos | `fundacao/identidade-visual.md` |
| Sócios e áreas | `fundacao/escritorio.md` |
| Clientes do escritório | `clientes/*/cliente.md` |

Se o playbook e esta skill divergirem, vale o playbook. Ele é do escritório, e muda sem que esta skill precise mudar.

## Passo a passo

### 1. Ache a transcrição

Ela está no `documentos/` da pasta do caso (`clientes/<cliente>/<caso>/documentos/`) ou em `entrada/`. Se estiver em `entrada/`, crie a pasta do cliente e do caso e mova a transcrição para o `documentos/` dela. Se o advogado colou o texto na conversa, grave-o primeiro nesse `documentos/`, com o nome `aaaa-mm-dd-primeiro-atendimento.md`, sem alterar nada: a base guarda a fonte, e a proposta precisa poder ser conferida contra ela.

### 2. Escolha o playbook

Cada playbook diz, no começo, quando deve ser usado. Havendo disputa, processo ou notificação recebida, é contencioso; se o cliente quer estruturar, prevenir ou revisar, é consultivo. Se a demanda não cabe em nenhum dos dois, diga isso ao advogado e pare: não improvise um playbook.

### 3. Leia antes de escrever

Leia o playbook inteiro, `fundacao/honorarios.md` inteiro e **todos** os `cliente.md` da pasta `clientes/`. Pasta de cliente sem `cliente.md` também conta: confira os nomes dos documentos dela. A checagem de conflito depende de você ter lido todos, inclusive as empresas do grupo de cada cliente.

### 4. Siga o playbook, na ordem

Faça o que ele manda, e pare onde ele manda parar. Há três desfechos possíveis:

| Situação | O que você entrega |
|---|---|
| Indício de conflito de interesses | Só o material para o advogado. **Nenhuma minuta, nenhum Word.** |
| Falta uma resposta mínima para precificar | Minuta sem honorários, marcada como documento interno, e a lista de perguntas |
| Tudo respondido | Minuta completa, com honorários |

Duas regras de trabalho valem em qualquer desfecho:

- **Toda conta é feita rodando código**, nunca de cabeça: horas vezes valor, margem, percentuais, parcelas, somas. Um erro de centavos numa proposta custa a confiança do cliente. A memória de cálculo mostra cada parcela da conta.
- **O que você não sabe vira `[PENDENTE: ...]`**, e não uma suposição escrita como fato. Razão social, CNPJ, sobrenome, nome de quem assina: se não foi dito, é pendência.

### 5. Grave os arquivos

Grave na pasta `trabalho/` do caso (`clientes/<cliente>/<caso>/trabalho/`), criando-a se não existir, com a data de hoje no começo de cada nome:

- `aaaa-mm-dd-proposta-para-o-advogado.md`: sempre. Tudo o que o playbook manda entregar junto com a minuta, na ordem que ele indica. Os avisos de conflito e de prazo vêm no topo, antes de qualquer outra coisa.
- `aaaa-mm-dd-proposta.md`: só quando houver minuta. É o texto que vai para o cliente, e nada do que é interno entra nele.

A proposta segue o formato da skill `documento-padrao`: começa com o cabeçalho de capa (`documento`, `titulo`, `cliente`, `data`), não repete no corpo o nome do escritório nem os dados da capa, usa `##` para as seções numeradas da estrutura do playbook e termina com a página de aceite, feita com `[quebra de página]`, `[local e data]` e um `[assinatura: ...]` para cada pessoa que assina. Leia o `SKILL.md` daquela skill para ver o formato completo.

### 6. Gere o Word

Só quando houver a proposta. Rode o script da skill `documento-padrao`, **sem** `--final`:

```bash
python3 .claude/skills/documento-padrao/scripts/gerar_docx.py \
  "clientes/<cliente>/<caso>/trabalho/<aaaa-mm-dd>-proposta.md" \
  "clientes/<cliente>/<caso>/trabalho/Proposta - <cliente> - <tema> - <aaaa-mm-dd>.docx"
```

A data da proposta, na capa e no nome do arquivo, é a de hoje. Se o advogado prometeu ao cliente uma data de envio, use essa e avise. O arquivo sai com "MINUTA - " na frente e com a marca de minuta nas páginas. Leia o que o script imprime e repasse ao advogado as pendências que ele listar.

### 7. Atualize as fichas

Atualize `clientes/<cliente>/cliente.md` e o `caso.md` do caso, nos modelos de `conhecimento/modelos/`: o estado atual em cima, o log embaixo. Se ainda não existirem, crie. Quem ainda não contratou entra como prospecto. O playbook diz o que vai em cada parte. Ponha em `pendencias.md` o que depende do sócio.

Não altere o arquivo de um cliente atual envolvido num conflito. Essa decisão é dos sócios.

### 8. Responda ao advogado

Curto, nesta ordem:

1. Avisos: prazo em curso e resultado da checagem de conflito.
2. O desfecho: se há minuta, e o valor, quando houver.
3. O que exige aval do sócio, em uma linha por ponto.
4. As pendências.
5. Onde estão os arquivos.

Não cole a proposta inteira na conversa. Ela está no arquivo.

## Depois da aprovação

Quando o advogado disser que o sócio aprovou, e só então:

1. Aplique as mudanças que ele pediu à proposta e resolva as pendências com o que ele informar.
2. Gere de novo com `--final`. Se o script recusar, ainda há pendência: mostre a lista ao advogado.
3. Registre na ficha do cliente a aprovação e, quando ele informar, o envio, com data e valor.

O e-mail ao cliente é um rascunho, que o advogado manda. Esta skill não envia nada.

## Por que é assim

- **A minuta não é enviada sem aval** porque a política de honorários exige que toda proposta passe pelo sócio, e porque a proposta compromete o escritório.
- **Com conflito, não há minuta** porque um documento pronto cria pressão para ser usado. O que os sócios precisam decidir, nesse momento, é se o escritório pode atender.
- **As regras ficam na base e não aqui** porque o escritório muda de preço e de política, e quer mudar num lugar só.
