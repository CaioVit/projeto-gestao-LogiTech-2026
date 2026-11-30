"""Modelo discreto de reposição por produto, resolvido por enumeração inteira."""
from __future__ import annotations

import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "02-Analise-de-Dados" / "dados" / "estoque.csv"
FIXED_ORDER_COST = 12.0
SHORTAGE_PENALTY = 14.0
MAX_BUY = 100


def optimize_replenishment(stock: int, demand: int, unit_cost: float,
                           fixed_cost: float = FIXED_ORDER_COST,
                           shortage_penalty: float = SHORTAGE_PENALTY,
                           max_buy: int = MAX_BUY) -> tuple[float, int, int]:
    """Retorna (custo objetivo, quantidade comprada, falta residual)."""
    if min(stock, demand, max_buy) < 0 or min(unit_cost, fixed_cost, shortage_penalty) < 0:
        raise ValueError("Parâmetros do modelo não podem ser negativos.")
    candidates = []
    for quantity in range(max_buy + 1):
        shortage = max(0, demand - stock - quantity)
        order_cost = quantity * unit_cost + (fixed_cost if quantity > 0 else 0)
        total_cost = order_cost + shortage * shortage_penalty
        candidates.append((round(total_cost, 4), quantity, shortage))
    return min(candidates)


def load_products() -> list[dict[str, str]]:
    with DATA.open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def main() -> None:
    products = load_products()
    print("MODELO DE REPOSIÇÃO — dados e parâmetros simulados")
    print(f"Custo fixo por pedido: R$ {FIXED_ORDER_COST:.2f} | Penalidade por unidade em falta: R$ {SHORTAGE_PENALTY:.2f}")
    print("Produto | Estoque | Demanda | Comprar | Falta residual | Custo objetivo")
    total_buy = total_shortage = total_objective = 0
    for row in products:
        result = optimize_replenishment(int(row["estoque_atual"]), int(row["demanda_mensal"]), float(row["custo_unitario"]))
        cost, quantity, shortage = result
        total_buy += quantity
        total_shortage += shortage
        total_objective += cost
        print(f"{row['produto']} | {row['estoque_atual']} | {row['demanda_mensal']} | {quantity} | {shortage} | R$ {cost:.2f}")
    print(f"TOTAL | — | — | {total_buy} | {total_shortage} | R$ {total_objective:.2f}")


if __name__ == "__main__":
    main()
