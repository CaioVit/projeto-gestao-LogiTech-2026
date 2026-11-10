from pathlib import Path
import csv
try: import matplotlib.pyplot as plt
except ImportError: raise SystemExit("Instale: python -m pip install matplotlib")
root=Path(__file__).resolve().parents[1]
with (root/"dados"/"estoque_tratado.csv").open(encoding="utf-8",newline="") as f: rows=list(csv.DictReader(f))
names=[r["produto"] for r in rows]; stock=[int(r["estoque_atual"]) for r in rows]; demand=[int(r["demanda_mensal"]) for r in rows]
plt.figure(figsize=(10,5)); plt.bar(names,stock,label="Estoque atual"); plt.plot(names,demand,marker="o",label="Demanda mensal")
plt.xticks(rotation=45,ha="right"); plt.ylabel("Unidades"); plt.title("Estoque versus demanda — dados simulados"); plt.legend(); plt.tight_layout()
out=root/"graficos"; out.mkdir(exist_ok=True); plt.savefig(out/"estoque_vs_demanda.png",dpi=160); print("Gráfico salvo.")
