import json
import re
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
BRUTOS_DIR = BASE_DIR / "dados" / "dados_brutos"
OUT_DIR = BASE_DIR / "dados"

rows = []

for path in sorted(BRUTOS_DIR.glob("*.json")):
    data = json.loads(path.read_text(encoding="utf-8", errors="replace"))
    job = data["jobs"][0]
    jobname = job["jobname"]

    match = re.match(r"(ssd|hd)_(read|write)_(4k|64k|1m)", jobname)
    if not match:
        continue

    device_raw, op_raw, block_raw = match.groups()

    dispositivo = device_raw.upper()
    operacao = "Leitura" if op_raw == "read" else "Escrita"
    tamanho_bloco = {"4k": "4 KB", "64k": "64 KB", "1m": "1 MB"}[block_raw]
    stats = job[op_raw]

    rep_match = re.search(r"_rep(\d+)\.json$", path.name)
    repeticao = int(rep_match.group(1)) if rep_match else None

    rows.append({
        "arquivo": path.name,
        "dispositivo": dispositivo,
        "operacao": operacao,
        "tamanho_bloco": tamanho_bloco,
        "repeticao": repeticao,
        "throughput_mbps": stats["bw_bytes"] / 1_000_000,
        "iops": stats["iops"],
        "latencia_ms": stats["lat_ns"]["mean"] / 1_000_000
    })

df = pd.DataFrame(rows)
df.to_csv(OUT_DIR / "resultados_fio_brutos.csv", index=False)

resumo = (
    df.groupby(["dispositivo", "operacao", "tamanho_bloco"])
    .agg(
        throughput_mbps_media=("throughput_mbps", "mean"),
        throughput_mbps_desvio=("throughput_mbps", "std"),
        iops_media=("iops", "mean"),
        iops_desvio=("iops", "std"),
        latencia_ms_media=("latencia_ms", "mean"),
        latencia_ms_desvio=("latencia_ms", "std"),
        repeticoes=("repeticao", "count")
    )
    .reset_index()
)

ordem_dispositivo = {"SSD": 0, "HD": 1}
ordem_operacao = {"Leitura": 0, "Escrita": 1}
ordem_bloco = {"4 KB": 0, "64 KB": 1, "1 MB": 2}
resumo["ordem_dispositivo"] = resumo["dispositivo"].map(ordem_dispositivo)
resumo["ordem_operacao"] = resumo["operacao"].map(ordem_operacao)
resumo["ordem_bloco"] = resumo["tamanho_bloco"].map(ordem_bloco)

resumo = (
    resumo.sort_values(["ordem_dispositivo", "ordem_operacao", "ordem_bloco"])
    .drop(columns=["ordem_dispositivo", "ordem_operacao", "ordem_bloco"])
)

resumo.to_csv(OUT_DIR / "resultados_fio_resumo.csv", index=False)
print("Arquivos CSV gerados em:", OUT_DIR)
