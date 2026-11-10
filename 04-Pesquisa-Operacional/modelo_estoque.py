from pathlib import Path
import csv, math
root=Path(__file__).resolve().parents[1]
data=root/"02-Analise-de-Dados/dados/estoque.csv"
FIXED=12.0; SHORTAGE_PENALTY=8.0; MAX_BUY=100
with data.open(encoding="utf-8",newline="") as f: rows=list(csv.DictReader(f))
print("Reposição: minimização de custo de compra + custo fixo + penalidade por falta")
for r in rows:
    stock=int(r["estoque_atual"]); demand=int(r["demanda_mensal"]); unit=float(r["custo_unitario"])
    best=min((q*unit+(FIXED if q else 0)+max(0,demand-stock-q)*SHORTAGE_PENALTY,q,max(0,demand-stock-q)) for q in range(MAX_BUY+1))
    print(f'{r["produto"]}: comprar {best[1]} un.; falta residual={best[2]}; custo objetivo={best[0]:.2f}')
