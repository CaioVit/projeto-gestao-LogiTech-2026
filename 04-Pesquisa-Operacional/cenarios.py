"""Executa cenários de sensibilidade para reposição e distribuição."""
from __future__ import annotations

import csv
import math
from pathlib import Path
from modelo_estoque import optimize_replenishment, FIXED_ORDER_COST, SHORTAGE_PENALTY, MAX_BUY
from modelo_distribuicao import solve_distribution, DEMAND, CAPACITY_A, CAPACITY_B, COST_A, COST_B

ROOT = Path(__file__).resolve().parents[1]
STOCK_FILE = ROOT / "02-Analise-de-Dados" / "dados" / "estoque.csv"


def inventory_scenario(label: str, demand_multiplier: float = 1.0,
                       cost_multiplier: float = 1.0, penalty_multiplier: float = 1.0):
    with STOCK_FILE.open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    total_quantity = total_shortage = total_cost = 0
    for row in rows:
        stock = int(row["estoque_atual"])
        demand = math.ceil(int(row["demanda_mensal"]) * demand_multiplier)
        unit_cost = float(row["custo_unitario"]) * cost_multiplier
        cost, quantity, shortage = optimize_replenishment(
            stock, demand, unit_cost, FIXED_ORDER_COST,
            SHORTAGE_PENALTY * penalty_multiplier, MAX_BUY,
        )
        total_quantity += quantity
        total_shortage += shortage
        total_cost += cost
    return label, total_quantity, total_shortage, round(total_cost, 2)


def distribution_scenario(label: str, cap_a: int = CAPACITY_A, cap_b: int = CAPACITY_B,
                          cost_a: list[float] | None = None):
    result = solve_distribution(DEMAND, cap_a, cap_b, cost_a or COST_A, COST_B)
    return (label, None, None) if result is None else (label, result[0], sum(result[1]), sum(result[2]))


def main() -> None:
    print("CENÁRIOS DE REPOSIÇÃO")
    print("Cenário | Compra sugerida (un.) | Falta residual (un.) | Custo objetivo")
    scenarios = [
        inventory_scenario("Base"),
        inventory_scenario("Demanda +20%", demand_multiplier=1.2),
        inventory_scenario("Custo unitário +10%", cost_multiplier=1.1),
        inventory_scenario("Penalidade por falta x2", penalty_multiplier=2.0),
    ]
    for row in scenarios:
        print(f"{row[0]} | {row[1]} | {row[2]} | R$ {row[3]:.2f}")

    print("\nCENÁRIOS DE DISTRIBUIÇÃO")
    print("Cenário | Custo mínimo | Volume Centro A | Volume Centro B")
    dist = [
        distribution_scenario("Base"),
        distribution_scenario("Capacidade A reduzida para 50", cap_a=50),
        distribution_scenario("Capacidade B reduzida para 40", cap_b=40),
        distribution_scenario("Custo A -> Região 1 +20%", cost_a=[4.8, 6, 5]),
    ]
    for label, cost, a_total, b_total in dist:
        if cost is None:
            print(f"{label} | Sem solução viável | — | —")
        else:
            print(f"{label} | R$ {cost:.2f} | {a_total} | {b_total}")


if __name__ == "__main__":
    main()
