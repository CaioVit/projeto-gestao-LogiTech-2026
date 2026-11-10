# Dois centros, três regiões. Dados/custos simulados.
from itertools import product
demand=[40,35,25]; capA=60; capB=50
costA=[4,6,5]; costB=[5,4,7]
best=None
for a1 in range(demand[0]+1):
 for a2 in range(demand[1]+1):
  for a3 in range(demand[2]+1):
   a=[a1,a2,a3]; b=[demand[i]-a[i] for i in range(3)]
   if sum(a)>capA or sum(b)>capB: continue
   total=sum(a[i]*costA[i]+b[i]*costB[i] for i in range(3))
   if best is None or total<best[0]: best=(total,a,b)
print("Modelo de distribuição")
if best is None: print("Sem solução viável.")
else:
 total,a,b=best; print("Custo mínimo:",total)
 for i in range(3): print(f"Região {i+1}: A={a[i]}; B={b[i]}; demanda={demand[i]}")
 print("Capacidade utilizada A/B:",sum(a),"/",sum(b))
