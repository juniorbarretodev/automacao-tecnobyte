from openpyxl import load_workbook
from datetime import datetime


COLUNAS_ESPERADAS = [
    "codigo", "tipo", "gtin", "referencia", "localizacao",
    "descricao", "unidade", "complemento", "preco_custo",
    "markup", "preco_venda", "ativo", "fabricante", "grupo",
    "estoque", "estoque_disponivel", "estoque_minimo",
    "peso_liquido", "peso_bruto", "comissao", "escala_relevante",
    "data_emissao", "quantidade_entrada", "preco_ultima_compra",
]


def ler_produtos(path: str) -> list[dict]:
    wb = load_workbook(path, read_only=True)
    ws = wb.active
    if ws is None:
        wb.close()
        raise ValueError("Planilha vazia ou sem abas ativas.")
    from typing import Any
    rows_iter = ws.iter_rows(values_only=True)
    rows: list[tuple[Any, ...]] = list(rows_iter) if rows_iter else []
    wb.close()

    if not rows:
        raise ValueError("Planilha vazia.")

    header = [str(c).strip() if c else "" for c in rows[0]]
    produtos = []

    import itertools
    for linha in itertools.islice(rows, 1, None):
        if all(v is None for v in linha):
            continue  # pula linhas vazias
        produto = {}
        for i, chave in enumerate(COLUNAS_ESPERADAS):
            valor = linha[i] if i < len(linha) else None
            # Converte datetime para string formatada
            if isinstance(valor, datetime):
                valor = valor.strftime("%d/%m/%Y")
            # Converte None para string vazia
            if valor is None:
                valor = ""
            produto[chave] = valor
        produtos.append(produto)

    if not produtos:
        raise ValueError("Nenhum produto encontrado na planilha.")

    return produtos
