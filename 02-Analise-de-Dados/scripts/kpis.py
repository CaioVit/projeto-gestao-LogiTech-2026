"""Calcula os três KPIs centrais e métricas complementares do estoque."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "dados" / "estoque_tratado.csv"


def main() -> None:
    if not DATA.exists():
        raise SystemExit("Arquivo tratado ausente. Execute etl.py primeiro.")
    with DATA.open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    if not rows:
        raise SystemExit("A base tratada está vazia.")

    stock_value = sum(int(r["estoque_atual"]) * float(r["custo_unitario"]) for r in rows)
    below_rows = [r for r in rows if int(r["estoque_atual"]) < int(r["demanda_mensal"])]
    coverages = [float(r["cobertura_meses"]) for r in rows if r["cobertura_meses"]]
    total_sales = sum(int(r["vendas_periodo"]) for r in rows)
    months = None
    # O número de meses está no metadado impresso pelo ETL; a média mensal por SKU já está na tabela.
    avg_monthly_sales = sum(float(r["media_vendas_mensais"]) for r in rows)
    average_coverage = sum(coverages) / len(coverages) if coverages else 0

    print("KPIs — LogiTech Distribuição (base simulada)")
    print(f"1. Valor estimado do estoque: R$ {stock_value:,.2f}")
    print(f"2. SKUs abaixo da demanda mensal: {len(below_rows)}/{len(rows)} ({len(below_rows)/len(rows)*100:.1f}%)")
    print(f"3. Cobertura média de estoque: {average_coverage:.2f} meses")
    print(f"Métrica complementar — vendas médias mensais agregadas: {avg_monthly_sales:,.1f} unidades")
    print(f"Vendas acumuladas no período observado: {total_sales} unidades")
    print("Itens abaixo da demanda: " + (", ".join(r["produto"] for r in below_rows) if below_rows else "nenhum"))
    print("Interpretação: itens com cobertura inferior a 1 mês exigem análise de prazo de reposição, estoque de segurança e sazonalidade.")


if __name__ == "__main__":
    main()
