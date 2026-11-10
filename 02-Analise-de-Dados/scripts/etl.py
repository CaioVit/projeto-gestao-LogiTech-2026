from pathlib import Path
import csv
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"dados"
def read(path):
    with path.open(encoding="utf-8",newline="") as f: return list(csv.DictReader(f))
def main():
    stock=read(DATA/"estoque.csv"); sales=read(DATA/"vendas.csv")
    sold={}
    for r in sales:
        q=int(r["quantidade"])
        if q<0: raise ValueError("Venda negativa")
        sold[r["produto_id"].strip()]=sold.get(r["produto_id"].strip(),0)+q
    out=[]
    for r in stock:
        current=int(r["estoque_atual"]); demand=int(r["demanda_mensal"])
        if current<0 or demand<0: raise ValueError("Estoque/demanda negativos")
        out.append({"produto_id":r["produto_id"].strip(),"produto":r["produto"].strip(),
          "categoria":r["categoria"].strip(),"estoque_atual":current,
          "preco_venda":float(r["preco_venda"]),"custo_unitario":float(r["custo_unitario"]),
          "demanda_mensal":demand,"vendas_periodo":sold.get(r["produto_id"].strip(),0),
          "cobertura_meses":round(current/demand,2) if demand else 0})
    target=DATA/"estoque_tratado.csv"
    with target.open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=out[0].keys()); w.writeheader(); w.writerows(out)
    print(f"ETL concluído: {len(out)} produtos -> {target}")
if __name__=="__main__": main()
