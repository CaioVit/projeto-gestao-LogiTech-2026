from pathlib import Path
import subprocess,sys,csv
root=Path(__file__).resolve().parents[2]
subprocess.run([sys.executable,str(root/"02-Analise-de-Dados/scripts/etl.py")],check=True)
p=root/"02-Analise-de-Dados/dados/estoque_tratado.csv"
with p.open(encoding="utf-8",newline="") as f: rows=list(csv.DictReader(f))
assert len(rows)==10
assert all(int(r["estoque_atual"])>=0 and float(r["cobertura_meses"])>=0 for r in rows)
print("Testes básicos do ETL: OK")
