"""Modelo de transporte de dois centros para três regiões, por enumeração."""
from __future__ import annotations

from itertools import product

DEMAND = [40, 35, 25]
CAPACITY_A = 60
CAPACITY_B = 50
COST_A = [4, 6, 5]
COST_B = [5, 4, 7]


def solve_distribution(demand: list[int], cap_a: int, cap_b: int,
                       cost_a: list[float], cost_b: list[float]):
    if len(demand) != len(cost_a) or len(demand) != len(cost_b):
        raise ValueError("Demanda e vetores de custo devem ter o mesmo tamanho.")
    if any(v < 0 for v in demand + [cap_a, cap_b]):
        raise ValueError("Demandas e capacidades não podem ser negativas.")
    best = None
    for allocation_a in product(*(range(q + 1) for q in demand)):
        allocation_b = tuple(demand[i] - allocation_a[i] for i in range(len(demand)))
        if sum(allocation_a) > cap_a or sum(allocation_b) > cap_b:
            continue
        objective = sum(allocation_a[i] * cost_a[i] + allocation_b[i] * cost_b[i]
                        for i in range(len(demand)))
        candidate = (objective, allocation_a, allocation_b)
        if best is None or candidate < best:
            best = candidate
    return best


def main() -> None:
    result = solve_distribution(DEMAND, CAPACITY_A, CAPACITY_B, COST_A, COST_B)
    print("MODELO DE DISTRIBUIÇÃO — dados e custos simulados")
    print(f"Demanda total: {sum(DEMAND)} | Capacidade A/B: {CAPACITY_A}/{CAPACITY_B}")
    if result is None:
        print("Não há solução viável: capacidade total insuficiente ou dados incompatíveis.")
        return
    objective, allocation_a, allocation_b = result
    print(f"Custo mínimo: R$ {objective:.2f}")
    for i, demand in enumerate(DEMAND, start=1):
        print(f"Região {i}: Centro A={allocation_a[i-1]} | Centro B={allocation_b[i-1]} | Demanda={demand}")
    used_a, used_b = sum(allocation_a), sum(allocation_b)
    print(f"Capacidade usada: A={used_a}/{CAPACITY_A}; B={used_b}/{CAPACITY_B}")
    print(f"Capacidade ociosa: A={CAPACITY_A-used_a}; B={CAPACITY_B-used_b}")


if __name__ == "__main__":
    main()
