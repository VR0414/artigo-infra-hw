# Impacto do Tamanho de Bloco no Desempenho de SSDs e HDs Utilizando a Ferramenta fio

Este repositório contém os dados, gráficos, comandos e scripts utilizados no artigo da disciplina de Infraestrutura de Hardware.

## Autor

Vitor Roberto Lima Braga Gadelha de Albuquerque

## Objetivo

Avaliar o impacto do tamanho do bloco no desempenho de dispositivos SSD e HD em operações sequenciais de leitura e escrita utilizando a ferramenta `fio`.

## Ambiente experimental

| Componente | Especificação |
|---|---|
| Processador | Intel Core i7-2600 @ 3.40 GHz |
| Memória RAM | 16 GB DDR3 |
| SSD | Kingston SA400S37480G – 480 GB |
| HD | Hitachi HUS724030ALE641 – 3 TB |
| Sistema Operacional | Windows 11 |
| Ferramenta | fio 3.42 |

## Experimentos

Foram avaliados dois dispositivos:

- SSD Kingston SA400S37480G
- HD Hitachi HUS724030ALE641

Foram consideradas duas operações:

- Leitura sequencial
- Escrita sequencial

Foram testados três tamanhos de bloco:

- 4 KB
- 64 KB
- 1 MB

Cada configuração experimental foi executada 10 vezes, totalizando 120 execuções.

As métricas analisadas foram:

- Throughput médio (MB/s)
- IOPS médio
- Latência média (ms)
- Desvio padrão das métricas

## Estrutura do repositório

```text
artigo-infra-hw/
│
├── README.md
├── comandos_fio.md
│
├── dados/
│   ├── resultados_fio.csv
│   ├── resultados_fio_resumo.csv
│   ├── resultados_fio_brutos.csv
│   └── dados_brutos/
│       ├── ssd_read_4k_rep1.json
│       ├── ...
│       └── hd_write_1m_rep10.json
│
├── graficos/
│   ├── grafico_throughput.png
│   ├── grafico_latencia.png
│   ├── grafico_iops.png
│   ├── grafico_throughput_final.png
│   ├── grafico_latencia_final.png
│   └── grafico_iops_final.png
│
├── scripts/
│   ├── processar_jsons.py
│   └── gerar_graficos.py
│
└── artigo/
    └── Impacto do Tamanho de Bloco no Desempenho de SSDs e HDs Utilizando a Ferramenta fio.pdf
```

## Como reproduzir os resultados

Instale as dependências:

```bash
pip install pandas matplotlib
```

Para processar os arquivos JSON brutos e gerar os CSVs:

```bash
python scripts/processar_jsons.py
```

Para gerar novamente os gráficos:

```bash
python scripts/gerar_graficos.py
```

## Dados

Os dados consolidados estão disponíveis em:

```text
dados/resultados_fio_resumo.csv
```

Os dados por repetição estão disponíveis em:

```text
dados/resultados_fio_brutos.csv
```

Os arquivos JSON originais gerados pelo `fio` estão em:

```text
dados/dados_brutos/
```

## Comandos

Os comandos utilizados para executar os benchmarks estão disponíveis em:

```text
comandos_fio.md
```
