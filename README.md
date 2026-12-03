# Fibra óptica DTS + drone

Medição do perfil vertical de temperatura com fibra óptica (DTS) içada por drone
DJI Matrice 350 RTK. Ensaio de 19/11/2026, 11:35–11:54 (UTC−3).

**Resumo dos resultados, gráfico a gráfico: [APRESENTACAO.md](APRESENTACAO.md)**

## Estrutura

| Pasta | Conteúdo |
| --- | --- |
| `documentos/` | Gráficos originais do DTS (heatmap e perfis) e dados horários da estação INMET A711 (São Carlos) |
| `flight_record/` | Logs de voo DJI originais (`.txt` criptografados, v14) e `.DAT` da aeronave |
| `dados_drone/` | Telemetria descriptografada em CSV (10 Hz) |
| `analise/` | Script que gera os gráficos de correlação drone × DTS |
| `graficos/` | Gráficos gerados e matriz DTS reconstruída da imagem (aproximada) |

## Reproduzir

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python analise/graficos_drone_dts.py
```

## Descriptografar os logs DJI

Os logs `.txt` (formato v14) exigem uma chave da DJI Open API
(developer.dji.com → Apps → Create App → App Type: Open API).
Ferramenta usada: [dji-log-parser](https://github.com/lvauvillier/dji-log-parser) **v0.5.7**.

```bash
dji-log --api-key "$DJI_API_KEY" -c dados_drone/voo_principal_11-36-31.csv \
  "flight_record/Flight Record/DJIFlightRecord_2026-11-19_[11-36-31].txt"
```

A chave não deve ser commitada: use a variável de ambiente `DJI_API_KEY`.

## Observações

- As temperaturas em `graficos/dts_reconstruido_da_imagem_APROXIMADO.csv` foram extraídas
  das cores do heatmap (~±0,5 °C). Substituir pelos dados brutos do DTS quando disponíveis.
- Relatório com a explicação de cada gráfico: documento "Fibra óptica DTS + drone: análise dos gráficos".
