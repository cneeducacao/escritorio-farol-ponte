---
name: cronologia-do-caso
description: Monta a cronologia de um caso a partir dos documentos da pasta do caso, em tabela, do mais antigo para o mais novo, com o documento de origem de cada evento, e aponta numa seção separada os fatos que aparecem com datas diferentes em documentos diferentes. Use quando o advogado pedir a cronologia, a linha do tempo, a sequência dos fatos ou "o que aconteceu e quando" num caso.
---

# Cronologia do caso

Versão de referência, para quem não conseguiu criar a sua na aula. A sua, feita a partir das suas correções, vale mais que esta.

## Passo a passo

1. Leia todos os arquivos de `documentos/` da pasta do caso. Não pule nenhum, e não deduza o conteúdo pelo nome do arquivo.
2. Para cada fato com data, anote: a data, o que aconteceu, e o documento de onde veio.
3. Monte uma tabela, do mais antigo para o mais novo, com as colunas: Data | O que aconteceu | Documento de origem.
4. Fato sem data precisa: marque "data não informada" e ponha numa lista separada.
5. **Divergências:** se o mesmo fato aparece com datas diferentes em documentos diferentes, não escolha uma: liste numa seção "Datas que não batem", com as duas datas e os dois documentos. Diga qual documento é mais confiável e por quê (por exemplo, uma certidão do oficial vale mais que a lembrança do cliente), marcando isso como inferência.
6. No fim, diga quantos documentos leu e quais não conseguiu ler.

## O que esta skill não faz

- Não calcula prazos processuais.
- Não grava nada, salvo se o advogado pedir; nesse caso, grava em `trabalho/` do caso, com a data no nome.
