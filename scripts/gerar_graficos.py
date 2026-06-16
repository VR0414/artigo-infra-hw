import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
CSV_PATH = BASE_DIR / "dados" / "resultados_fio_resumo.csv"
OUT_DIR = BASE_DIR / "graficos"
OUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(CSV_PATH)

ordem_dispositivo = {"SSD": 0, "HD": 1}
ordem_operacao = {"Leitura": 0, "Escrita": 1}
ordem_bloco = {"4 KB": 0, "64 KB": 1, "1 MB": 2}

df["ordem_dispositivo"] = df["dispositivo"].map(ordem_dispositivo)
df["ordem_operacao"] = df["operacao"].map(ordem_operacao)
df["ordem_bloco"] = df["tamanho_bloco"].map(ordem_bloco)
df = df.sort_values(["ordem_dispositivo", "ordem_operacao", "ordem_bloco"])

labels = [
    f"{row.dispositivo}\n{row.operacao}\n{row.tamanho_bloco}"
    for row in df.itertuples()
]

def plot_metric(media_col, desvio_col, ylabel, title, filename):
    plt.figure(figsize=(10, 5.8))
    plt.bar(labels, df[media_col], yerr=df[desvio_col], capsize=4)
    plt.ylabel(ylabel)
    plt.title(title)
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(OUT_DIR / filename, dpi=200, bbox_inches="tight")
    plt.close()

plot_metric(
    "throughput_mbps_media",
    "throughput_mbps_desvio",
    "Throughput médio (MB/s)",
    "Throughput médio por dispositivo, operação e tamanho de bloco",
    "grafico_throughput_final.png"
)

plot_metric(
    "latencia_ms_media",
    "latencia_ms_desvio",
    "Latência média (ms)",
    "Latência média por dispositivo, operação e tamanho de bloco",
    "grafico_latencia_final.png"
)

plot_metric(
    "iops_media",
    "iops_desvio",
    "IOPS médio",
    "IOPS médio por dispositivo, operação e tamanho de bloco",
    "grafico_iops_final.png"
)

print("Gráficos finais gerados na pasta:", OUT_DIR)
