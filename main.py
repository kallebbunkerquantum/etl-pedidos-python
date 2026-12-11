import csv
import json
from pathlib import Path


def extrair_pedidos(caminho_entrada: Path) -> list[dict]:
    """Lê os pedidos brutos de um arquivo JSON."""
    with caminho_entrada.open(mode="r", encoding="utf-8") as arquivo:
        return json.load(arquivo)


def transformar_pedidos(pedidos_brutos: list[dict]) -> list[dict]:
    """Filtra apenas pedidos aprovados e padroniza os campos."""
    pedidos_limpos = []

    for pedido in pedidos_brutos:
        status = str(pedido.get("status", "")).strip().lower()
        cliente = str(pedido.get("cliente", "")).strip().title()
        email = str(pedido.get("email", "")).strip().lower()

        if status != "aprovado" or not cliente:
            continue

        try:
            valor = round(float(pedido.get("valor", 0)), 2)
        except (ValueError, TypeError):
            continue

        if valor <= 0:
            continue

        pedidos_limpos.append({
            "id": pedido.get("id"),
            "cliente": cliente,
            "email": email,
            "valor": f"{valor:.2f}",
        })

    return pedidos_limpos


def salvar_csv(pedidos: list[dict], caminho_saida: Path) -> None:
    """Exporta os pedidos higienizados para um arquivo CSV."""
    caminho_saida.parent.mkdir(parents=True, exist_ok=True)
    colunas = ["id", "cliente", "email", "valor"]

    with caminho_saida.open(mode="w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=colunas)
        escritor.writeheader()
        escritor.writerows(pedidos)


def executar_pipeline() -> None:
    entrada = Path("data/pedidos_brutos.json")
    saida = Path("output/relatorio_aprovados.csv")

    brutos = extrair_pedidos(entrada)
    limpos = transformar_pedidos(brutos)
    salvar_csv(limpos, saida)

    print(f"Pipeline concluído: {len(limpos)} pedidos aprovados salvos em '{saida}'.")


if __name__ == "__main__":
    executar_pipeline()
