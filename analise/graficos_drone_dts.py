"""Correlação entre telemetria do drone (DJI) e temperatura DTS da fibra.

Entradas:
  dados_drone/voo_principal_11-36-31.csv   (exportado com dji-log-parser v0.5.7)
  documentos/heatmap_2026-11-19_Prof.Terra_SEL.png

Enquanto os dados brutos do DTS não estão disponíveis, a matriz de temperatura é
reconstruída a partir das cores do heatmap (inversão da barra de cores 25–50 °C).
Esses valores são APROXIMADOS (~±0,5 °C) e servem só para análise preliminar.

Saídas em graficos/.
"""
from pathlib import Path

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "graficos"
OUT.mkdir(exist_ok=True)

DIA = "2026-11-19"
FIBRA_TOTAL = 130.0  # m (eixo do DTS)

# Paleta (slots categóricos de referência) e tintas neutras
AZUL, LARANJA, AQUA = "#257de0", "#f47230", "#00b894"
TEXTO, TEXTO2, GRADE = "#191919", "#666666", "#e6e6e6"
FASE = {"subida": "#eef4fc", "pairando": "#f5f5f5", "descida": "#fdf1ea"}

plt.rcParams.update({
    "font.size": 10, "axes.edgecolor": "#bbbbbb", "axes.labelcolor": TEXTO,
    "xtick.color": TEXTO2, "ytick.color": TEXTO2, "axes.grid": True,
    "grid.color": GRADE, "grid.linewidth": 0.8, "axes.spines.top": False,
    "axes.spines.right": False, "lines.linewidth": 2, "figure.dpi": 150,
})


# --------------------------------------------------------------------------- drone
def carregar_drone() -> pd.DataFrame:
    df = pd.read_csv(ROOT / "dados_drone/voo_principal_11-36-31.csv", low_memory=False)
    df = df[df["CUSTOM.dateTime"].str.startswith("2026")].copy()
    df["t"] = (pd.to_datetime(df["CUSTOM.dateTime"], format="ISO8601").dt.tz_convert("America/Sao_Paulo")
               .dt.tz_localize(None))
    return df.set_index("t")[["OSD.height", "OSD.pitch", "OSD.roll", "OSD.zSpeed",
                              "OSD.latitude", "OSD.longitude", "BATTERY.temperature"]]


def fases(df: pd.DataFrame) -> dict:
    h = df["OSD.height"]
    topo = h.max()
    no_topo = h[h > topo - 0.5]
    return {
        "decolagem": h[h > 0.3].index[0],
        "topo": no_topo.index[0],
        "inicio_descida": no_topo.index[-1],
        "pouso": h[h > 0.3].index[-1],
        "altura_topo": topo,
    }


def sombrear(ax, f):
    ax.axvspan(f["decolagem"], f["topo"], color=FASE["subida"], zorder=0, lw=0)
    ax.axvspan(f["topo"], f["inicio_descida"], color=FASE["pairando"], zorder=0, lw=0)
    ax.axvspan(f["inicio_descida"], f["pouso"], color=FASE["descida"], zorder=0, lw=0)


# --------------------------------------------------------------- heatmap -> matriz
PX_X0, PX_X1 = 253, 2907     # 0 m, 130 m
PX_Y0, PX_Y1 = 76, 1463      # 11:35:00, 11:54:00
PX_CB_X, CB_T = 3005, (50.0, 25.0)  # coluna da barra de cores, topo/base


def reconstruir_dts():
    img = np.asarray(Image.open(ROOT / "documentos/heatmap_2026-11-19_Prof.Terra_SEL.png")
                     .convert("RGB")).astype(float)
    cb = img[PX_Y0 + 2:PX_Y1 - 2, PX_CB_X]
    cb_t = np.linspace(CB_T[0], CB_T[1], len(cb))
    area = img[PX_Y0 + 3:PX_Y1 - 2, PX_X0 + 3:PX_X1 - 2]
    # amostragem: ~0,25 m x ~5 s
    ys = np.linspace(0, area.shape[0] - 1, 228).astype(int)
    xs = np.linspace(0, area.shape[1] - 1, 520).astype(int)
    sub = area[np.ix_(ys, xs)].reshape(-1, 3)
    d2 = ((sub[:, None, :] - cb[None, :, :]) ** 2).sum(-1)
    idx = d2.argmin(1)
    temp = cb_t[idx]
    temp[np.sqrt(d2.min(1)) > 30] = np.nan  # pixels fora da escala (fundo branco)
    temp = temp.reshape(len(ys), len(xs))
    dist = (PX_X0 + 3 + xs - PX_X0) / (PX_X1 - PX_X0) * FIBRA_TOTAL
    t0 = pd.Timestamp(f"{DIA} 11:35:00")
    tempo = t0 + pd.to_timedelta((PX_Y0 + 3 + ys - PX_Y0) / (PX_Y1 - PX_Y0) * 19 * 60, unit="s")
    return pd.DataFrame(temp, index=tempo, columns=dist)


# ----------------------------------------------------------------------- figuras
def fig_voo(df, f):
    fig, axs = plt.subplots(3, 1, figsize=(10, 7.5), sharex=True,
                            gridspec_kw={"height_ratios": [1.4, 1, 1]})
    s = df.resample("1s").mean()
    for ax in axs:
        sombrear(ax, f)
    axs[0].plot(s.index, s["OSD.height"], color=AZUL)
    axs[0].set_ylabel("Altura do drone (m)")
    axs[0].annotate(f"{f['altura_topo']:.1f} m — pairando ~{(f['inicio_descida']-f['topo']).seconds/60:.0f} min",
                    (f["topo"] + (f["inicio_descida"] - f["topo"]) / 2, f["altura_topo"]),
                    xytext=(0, 8), textcoords="offset points", ha="center", color=TEXTO)
    axs[0].annotate(f"decolagem {f['decolagem']:%H:%M:%S}", (f["decolagem"], 0), xytext=(-6, 0),
                    textcoords="offset points", ha="right", va="center", color=TEXTO2, fontsize=9)
    axs[0].annotate(f"pouso {f['pouso']:%H:%M:%S}", (f["pouso"], 0), xytext=(6, 0),
                    textcoords="offset points", ha="left", va="center", color=TEXTO2, fontsize=9)

    p = df["OSD.pitch"].resample("1s").mean()
    axs[1].plot(p.index, p, color=GRADE.replace("e6", "c8"), lw=1)
    axs[1].plot(p.index, p.rolling(30, center=True).mean(), color=LARANJA)
    axs[1].set_ylabel("Pitch (°)\n(− = inclinado p/ oeste)")
    axs[1].axhline(0, color="#999999", lw=0.8)

    r = df["OSD.roll"].resample("1s").mean()
    axs[2].plot(r.index, r, color=GRADE.replace("e6", "c8"), lw=1)
    axs[2].plot(r.index, r.rolling(30, center=True).mean(), color=AQUA)
    axs[2].set_ylabel("Roll (°)")
    axs[2].axhline(0, color="#999999", lw=0.8)

    axs[-1].set_xlim(pd.Timestamp(f"{DIA} 11:35"), pd.Timestamp(f"{DIA} 11:54"))
    axs[-1].xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
    axs[-1].xaxis.set_major_locator(mdates.MinuteLocator(interval=2))
    axs[-1].set_xlabel("Horário (São Paulo, UTC−3)")
    fig.suptitle("Voo do drone — 19/11/2026 (subida · pairando · descida)", x=0.01, ha="left",
                 fontsize=12, color=TEXTO)
    fig.text(0.01, 0.935, "Linha fina: 1 s · linha grossa: média móvel 30 s. "
             "Inclinação maior = mais força para segurar a posição (vento + tração da fibra).",
             fontsize=9, color=TEXTO2)
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    fig.savefig(OUT / "1_voo_drone.png")
    plt.close(fig)


def fig_heatmap_fases(df, f):
    img = Image.open(ROOT / "documentos/heatmap_2026-11-19_Prof.Terra_SEL.png").convert("RGB")
    fig, ax = plt.subplots(figsize=(13, 6.6))
    ax.imshow(img)
    ax.axis("off")
    t0 = pd.Timestamp(f"{DIA} 11:35:00")

    def py(t):
        return PX_Y0 + (t - t0).total_seconds() / (19 * 60) * (PX_Y1 - PX_Y0)

    def px(m):
        return PX_X0 + m / FIBRA_TOTAL * (PX_X1 - PX_X0)

    # ponto onde a fibra deixa o chão, supondo fibra vertical sob o drone
    h = df["OSD.height"].resample("2s").mean().dropna()
    h = h[(h.index >= f["decolagem"]) & (h.index <= f["pouso"])]
    sai = FIBRA_TOTAL - h.values
    ax.plot([px(m) for m in sai], [py(t) for t in h.index], color="black", lw=2.2, ls="--")
    for k, txt in [("decolagem", "decolagem"), ("topo", "chega a 106,6 m"),
                   ("inicio_descida", "início da descida"), ("pouso", "pouso")]:
        y = py(f[k])
        ax.plot([px(0), px(FIBRA_TOTAL)], [y, y], color="black", lw=1, alpha=0.6)
        ax.text(px(FIBRA_TOTAL) - 15, y - 8, f"{txt} {f[k]:%H:%M:%S}", ha="right", va="bottom",
                fontsize=9, color="black",
                bbox=dict(fc="white", ec="none", alpha=0.75, pad=1.5))
    ax.text(px(60), py(pd.Timestamp(f"{DIA} 11:38:20")),
            "-- ponto em que a fibra sai do chão\n   (130 m − altura do drone)",
            fontsize=9, bbox=dict(fc="white", ec="none", alpha=0.8, pad=2))
    fig.tight_layout()
    fig.savefig(OUT / "2_heatmap_com_fases_do_voo.png")
    plt.close(fig)


def fig_perfis(dts, f):
    L0 = FIBRA_TOTAL - f["altura_topo"]  # comprimento de fibra no chão
    fig, ax = plt.subplots(figsize=(6.5, 7))
    janelas = [
        (f["topo"] + pd.Timedelta("30s"), pd.Timestamp(f"{DIA} 11:45:30"), AZUL, "vento mais forte"),
        (pd.Timestamp(f"{DIA} 11:46:00"), f["inicio_descida"] - pd.Timedelta("15s"), LARANJA, "vento mais fraco"),
    ]
    for a, b, cor, rot in janelas:
        m = dts.loc[a:b].mean()
        z = m.index.values - L0
        ok = z >= 0
        coef = np.polyfit(z[ok & (z > 5)], m.values[ok & (z > 5)], 1)
        ax.plot(m.values[ok], z[ok], color=cor,
                label=f"{a:%H:%M}–{b:%H:%M} ({rot}): {coef[0]*100:+.1f} °C/100 m")
        ax.plot(np.polyval(coef, [5, z.max()]), [5, z.max()], color=cor, lw=1, ls=":")
    ax.set_xlabel("Temperatura da fibra (°C)")
    ax.set_ylabel(f"Altura estimada (m)  =  posição na fibra − {L0:.1f} m")
    ax.set_title("Perfil vertical com o drone pairando a 106,6 m", loc="left", fontsize=11)
    ax.legend(frameon=False, loc="lower left", fontsize=9)
    fig.text(0.01, 0.005, "Preliminar: temperaturas extraídas das cores do heatmap (~±0,5 °C); "
             "supõe fibra vertical. Pontilhado = ajuste linear.", fontsize=7.5, color=TEXTO2)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(OUT / "3_perfil_vertical_Tz.png")
    plt.close(fig)


def fig_vento_temp(df, dts, f):
    L0 = FIBRA_TOTAL - f["altura_topo"]
    cols = [c for c in dts.columns if L0 + 10 <= c <= FIBRA_TOTAL - 5]
    tf = dts[cols].mean(1)
    fig, axs = plt.subplots(2, 1, figsize=(10, 6), sharex=True)
    for ax in axs:
        sombrear(ax, f)
    axs[0].plot(tf.index, tf.rolling(3, center=True).mean(), color=AZUL)
    axs[0].set_ylabel("Temperatura média\nda fibra no ar (°C)")
    axs[0].set_title(f"Fibra entre {L0+10:.0f} e {FIBRA_TOTAL-5:.0f} m (≈ 10 a 100 m de altura com o drone no topo)",
                     loc="left", fontsize=10, color=TEXTO2)
    p = df["OSD.pitch"].resample("5s").mean()
    axs[1].plot(p.index, -p.rolling(6, center=True).mean(), color=LARANJA)
    axs[1].set_ylabel("Inclinação contra o vento\n(−pitch, °)")
    axs[1].set_xlim(pd.Timestamp(f"{DIA} 11:35"), pd.Timestamp(f"{DIA} 11:54"))
    axs[1].xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
    axs[1].xaxis.set_major_locator(mdates.MinuteLocator(interval=2))
    axs[1].set_xlabel("Horário (São Paulo, UTC−3)")
    # correlação só no período pairando
    a, b = f["topo"] + pd.Timedelta("30s"), f["inicio_descida"]
    j = pd.concat([tf.loc[a:b].rename("T"),
                   (-df["OSD.pitch"]).resample("5s").mean().reindex(tf.loc[a:b].index, method="nearest").rename("P")],
                  axis=1).dropna()
    r = j.corr().iloc[0, 1]
    fig.suptitle("Indicador de vento (drone) × temperatura da fibra", x=0.01, ha="left", fontsize=12)
    fig.text(0.01, 0.92, f"Com o drone pairando: correlação r = {r:+.2f} (mais inclinação ↔ fibra mais fria?). "
             "Temperaturas preliminares extraídas da imagem.", fontsize=9, color=TEXTO2)
    fig.tight_layout(rect=(0, 0, 1, 0.91))
    fig.savefig(OUT / "4_vento_x_temperatura.png")
    plt.close(fig)
    return r


if __name__ == "__main__":
    df = carregar_drone()
    f = fases(df)
    for k, v in f.items():
        print(f"{k:16s} {v}")
    dts = reconstruir_dts()
    dts.to_csv(OUT / "dts_reconstruido_da_imagem_APROXIMADO.csv", float_format="%.2f")
    fig_voo(df, f)
    fig_heatmap_fases(df, f)
    fig_perfis(dts, f)
    r = fig_vento_temp(df, dts, f)
    print("correlação pitch x T (pairando):", round(r, 2))
    print("ok ->", OUT)
