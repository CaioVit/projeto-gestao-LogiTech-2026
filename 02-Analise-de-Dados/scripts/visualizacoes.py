"""Gera gráfico comparativo de estoque disponível e demanda mensal."""
import csv
from pathlib import Path

try:
    import matplotlib.pyplot as plt
except ImportError as exc:
    raise SystemExit("Dependência ausente. Execute: python -m pip install -r requirements.txt") from exc

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "dados" / "estoque_tratado.csv"
OUT = ROOT / "graficos"


def main() -> None:
    if not DATA.exists():
        raise SystemExit("Arquivo tratado ausente. Execute etl.py primeiro.")
    with DATA.open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    rows.sort(key=lambda r: float(r["cobertura_meses"] or 999))
    names = [r["produto"] for r in rows]
    stock = [int(r["estoque_atual"]) for r in rows]
    demand = [int(r["demanda_mensal"]) for r in rows]
    y = list(range(len(rows)))

    fig, ax = plt.subplots(figsize=(11, 6.5))
    height = 0.38
    ax.barh([v - height/2 for v in y], stock, height=height, label="Estoque atual")
    ax.barh([v + height/2 for v in y], demand, height=height, label="Demanda mensal")
    ax.set_yticks(y, names)
    ax.set_xlabel("Unidades")
    ax.set_title("Estoque atual versus demanda mensal")
    ax.legend(loc="lower right")
    ax.grid(axis="x", alpha=0.25)
    ax.invert_yaxis()
    fig.text(0.99, 0.01, "Fonte: base inteiramente simulada pela equipe", ha="right", fontsize=8)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / "estoque_vs_demanda.png", dpi=180, bbox_inches="tight")
    plt.close(fig)
    print(f"Gráfico salvo em: {OUT / 'estoque_vs_demanda.png'}")


if __name__ == "__main__":
    main()
