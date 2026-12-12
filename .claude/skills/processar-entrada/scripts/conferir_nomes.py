#!/usr/bin/env python3
"""Confere se os documentos dos casos seguem a regra de nomes da casa.

Uso, na pasta do escritório:
    python3 .claude/skills/processar-entrada/scripts/conferir_nomes.py
    python3 .claude/skills/processar-entrada/scripts/conferir_nomes.py clientes/rota-norte-logistica

Lê os tipos permitidos de fundacao/nomenclatura.md e os códigos de sociedade
das fichas de cliente (clientes/<cliente>/cliente.md). Confere, em cada pasta
documentos/ de cada caso:
  - o formato NN__ENT__TIPO__QUALIFICADOR__descricao[__STATUS].ext
  - se o TIPO está na tabela da casa
  - se o código da sociedade está na ficha do cliente (aviso, se a ficha não tiver códigos)
  - se a numeração não se repete
Termina com código 0 se tudo estiver certo, e 1 se houver erro.
Só usa a biblioteca padrão. Não altera nenhum arquivo.
"""
import re
import sys
from pathlib import Path

STATUS = {"RASC", "REV", "PRE-ASSINATURA", "ASSINADO", "PROTOCOLADA", "DUP"}
NOME = re.compile(
    r"^(?P<nn>\d{2})__(?P<ent>[A-Z]{3})__(?P<tipo>[A-Z]+(?:-[A-Z]+)*)__"
    r"(?P<qual>\d{4}-\d{2}-\d{2}|\d{4}|ALT-\d{2}|SD)__"
    r"(?P<desc>[a-z0-9]+(?:-[a-z0-9]+)*)"
    r"(?:__(?P<status>[A-Z]+(?:-[A-Z]+)*))?"
    r"\.(?P<ext>[a-z0-9]+)$"
)
IGNORAR = {"LEIA.md", ".DS_Store"}


def raiz_do_escritorio():
    p = Path.cwd()
    for c in [p, *p.parents]:
        if (c / "fundacao").is_dir() and (c / "clientes").is_dir():
            return c
    sys.exit("Rode na pasta do escritório (a que tem fundacao/ e clientes/).")


def tipos_da_casa(raiz):
    arq = raiz / "fundacao" / "nomenclatura.md"
    if not arq.exists():
        sys.exit("Falta fundacao/nomenclatura.md, a regra de nomes da casa.")
    texto = arq.read_text(encoding="utf-8")
    trecho = texto.split("**3. TIPO", 1)[-1].split("**4. QUALIFICADOR", 1)[0]
    return set(re.findall(r"^\| `([A-Z]+(?:-[A-Z]+)*)` \|", trecho, re.M))


def codigos_do_cliente(pasta_cliente):
    ficha = pasta_cliente / "cliente.md"
    if not ficha.exists():
        return None
    codigos = set(re.findall(r"`([A-Z]{3})`", ficha.read_text(encoding="utf-8")))
    return codigos or None


def conferir(raiz, alvo):
    tipos = tipos_da_casa(raiz)
    erros, avisos, total = [], [], 0
    pastas = sorted(alvo.glob("**/documentos")) if alvo.name != "documentos" else [alvo]
    for docs in pastas:
        if not docs.is_dir() or "clientes" not in docs.parts:
            continue
        caso = docs.parent
        cliente = caso.parent
        codigos = codigos_do_cliente(cliente)
        numeros = {}
        for f in sorted(docs.rglob("*")):
            if not f.is_file() or f.name in IGNORAR:
                continue
            rel = f.relative_to(raiz)
            total += 1
            m = NOME.match(f.name)
            if not m:
                erros.append(f"{rel}: o nome não segue NN__ENT__TIPO__QUALIFICADOR__descricao[__STATUS].ext")
                continue
            d = m.groupdict()
            if d["tipo"] not in tipos:
                erros.append(f"{rel}: o tipo {d['tipo']} não está na tabela de fundacao/nomenclatura.md")
            if d["status"] and d["status"] not in STATUS:
                erros.append(f"{rel}: o status {d['status']} não existe na regra")
            if d["status"] == "DUP" and f.parent.name != "duplicatas":
                erros.append(f"{rel}: duplicata fora de documentos/duplicatas/")
            if d["status"] == "DUP" and not any(o.name.startswith(d["nn"] + "__") for o in docs.iterdir() if o.is_file()):
                erros.append(f"{rel}: duplicata do documento {d['nn']}, que não existe em documentos/")
            if d["ent"] != "GRP":
                if codigos is None:
                    aviso = f"{cliente.relative_to(raiz)}: a ficha do cliente ainda não tem os códigos das sociedades; os códigos não foram conferidos"
                    if aviso not in avisos:
                        avisos.append(aviso)
                elif d["ent"] not in codigos:
                    erros.append(f"{rel}: o código {d['ent']} não está na ficha do cliente")
            if f.parent == docs:
                if d["nn"] in numeros:
                    erros.append(f"{rel}: o número {d['nn']} repete o de {numeros[d['nn']]}")
                numeros[d["nn"]] = f.name
    return total, erros, avisos


def main():
    raiz = raiz_do_escritorio()
    alvo = (raiz / sys.argv[1]).resolve() if len(sys.argv) > 1 else raiz / "clientes"
    total, erros, avisos = conferir(raiz, alvo)
    print(f"Documentos conferidos: {total}")
    for a in avisos:
        print(f"AVISO  {a}")
    for e in erros:
        print(f"ERRO   {e}")
    if not erros:
        print("Todos os nomes seguem a regra da casa.")
    sys.exit(1 if erros else 0)


if __name__ == "__main__":
    main()
