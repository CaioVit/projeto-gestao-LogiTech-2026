"""ETL reprodutível para os dados simulados da LogiTech Distribuição."""
from __future__ import annotations

import csv
import math
from collections import defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "dados"
STOCK_FILE = DATA / "estoque.csv"
SALES_FILE = DATA / "vendas.csv"
OUTPUT_FILE = DATA / "estoque_tratado.csv"
STOCK_FIELDS = {
    "produto_id", "produto", "categoria", "estoque_atual",
    "preco_venda", "custo_unitario", "demanda_mensal",
}
SALES_FIELDS = {"data", "produto_id", "quantidade"}


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        raise FileNotFoundError(f"Arquivo obrigatório não encontrado: {path}")
    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames:
            raise ValueError(f"Arquivo sem cabeçalho: {path.name}")
        return list(reader)


def require_fields(rows: list[dict[str, str]], fields: set[str], filename: str) -> None:
    # O cabeçalho é lido separadamente para evitar que colunas ausentes passem despercebidas.
    path = DATA / filename
    with path.open(encoding="utf-8-sig", newline="") as file:
        actual = set(csv.DictReader(file).fieldnames or [])
    missing = fields - actual
    if missing:
        raise ValueError(f"Colunas ausentes em {filename}: {', '.join(sorted(missing))}")


def to_int(value: str, field: str, product_id: str) -> int:
    try:
        number = int(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"Valor inteiro inválido em {field} para {product_id}: {value!r}") from exc
    if number < 0:
        raise ValueError(f"Valor negativo em {field} para {product_id}")
    return number


def to_float(value: str, field: str, product_id: str) -> float:
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"Valor numérico inválido em {field} para {product_id}: {value!r}") from exc
    if not math.isfinite(number) or number < 0:
        raise ValueError(f"Valor inválido em {field} para {product_id}: {value!r}")
    return number


def main() -> None:
    stock_rows = read_csv(STOCK_FILE)
    sales_rows = read_csv(SALES_FILE)
    require_fields(stock_rows, STOCK_FIELDS, STOCK_FILE.name)
    require_fields(sales_rows, SALES_FIELDS, SALES_FILE.name)
    if not stock_rows:
        raise ValueError("A base de estoque não pode estar vazia.")

    products: dict[str, dict[str, object]] = {}
    for row in stock_rows:
        product_id = (row.get("produto_id") or "").strip()
        if not product_id:
            raise ValueError("Há produto sem produto_id.")
        if product_id in products:
            raise ValueError(f"produto_id duplicado na base de estoque: {product_id}")
        product_name = (row.get("produto") or "").strip()
        if not product_name:
            raise ValueError(f"Produto sem nome: {product_id}")
        stock = to_int(row["estoque_atual"], "estoque_atual", product_id)
        demand = to_int(row["demanda_mensal"], "demanda_mensal", product_id)
        price = to_float(row["preco_venda"], "preco_venda", product_id)
        cost = to_float(row["custo_unitario"], "custo_unitario", product_id)
        products[product_id] = {
            "produto_id": product_id,
            "produto": product_name,
            "categoria": (row.get("categoria") or "").strip(),
            "estoque_atual": stock,
            "preco_venda": price,
            "custo_unitario": cost,
            "demanda_mensal": demand,
        }

    sold_by_product: dict[str, int] = defaultdict(int)
    observed_months: set[str] = set()
    for row in sales_rows:
        product_id = (row.get("produto_id") or "").strip()
        if product_id not in products:
            raise ValueError(f"Venda referencia produto inexistente: {product_id}")
        try:
            sale_date = date.fromisoformat((row.get("data") or "").strip())
        except ValueError as exc:
            raise ValueError(f"Data de venda inválida para {product_id}: {row.get('data')!r}") from exc
        quantity = to_int(row.get("quantidade", ""), "quantidade", product_id)
        observed_months.add(sale_date.strftime("%Y-%m"))
        sold_by_product[product_id] += quantity
    if not observed_months:
        raise ValueError("A base de vendas não possui meses observados.")
    month_count = len(observed_months)

    output = []
    for product_id, product in products.items():
        sales_total = sold_by_product.get(product_id, 0)
        demand = int(product["demanda_mensal"])
        stock = int(product["estoque_atual"])
        output.append({
            **product,
            "vendas_periodo": sales_total,
            "media_vendas_mensais": round(sales_total / month_count, 2),
            "cobertura_meses": round(stock / demand, 2) if demand else "",
        })

    fields = list(output[0].keys())
    with OUTPUT_FILE.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(output)
    print(f"ETL concluído: {len(output)} produtos, {month_count} meses observados.")
    print(f"Arquivo gerado: {OUTPUT_FILE.relative_to(ROOT.parent)}")


if __name__ == "__main__":
    main()
