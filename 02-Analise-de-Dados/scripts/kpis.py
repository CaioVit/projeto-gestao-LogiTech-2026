from pathlib import Path
import csv
ROOT=Path(__file__).resolve().parents[1]
p=ROOT/"dados"/"estoque_tratado.csv"
if not p.exists(): raise SystemExit("Execute etl.py primeiro")
with p.open(encoding="utf-8",newline="") as f: rows=list(csv.DictReader(f))
n=len(rows)
stock_value=sum(int(r["estoque_atual"])*float(r["custo_unitario"]) for r in rows)
below=sum(int(r["estoque_atual"])<int(r["demanda_mensal"]) for r in rows)
coverage=sum(float(r["cobertura_meses"]) for r in rows)/n if n else 0
print(f"1. Valor estimado do estoque: R$ {stock_value:,.2f}")
print(f"2. SKUs abaixo da demanda mensal: {below}/{n} ({below/n*100 if n else 0:.1f}%)")
print(f"3. Cobertura média: {coverage:.2f} meses")
print("Interpretação: itens abaixo da demanda e baixa cobertura merecem análise de reposição.")
