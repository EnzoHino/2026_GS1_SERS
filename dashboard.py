import matplotlib.pyplot as plt
import matplotlib.animation as animation
from monitor import gerar_dados, classificar_risco

HISTORICO = 60

# listas que guardam o historico de cada variavel
hist_nivel    = []
hist_chuva    = []
hist_satelite = []
hist_risco    = []   # 0 = normal, 1 = atencao, 2 = critico

fig, axs = plt.subplots(1, 3, figsize=(13, 4))
fig.patch.set_facecolor("#0d1117")
plt.subplots_adjust(wspace=0.35, top=0.82)


def atualizar(frame):
    dados = gerar_dados()
    risco = classificar_risco(dados)

    # adiciona os novos valores nas listas
    hist_nivel.append(dados["nivel_agua"])
    hist_chuva.append(dados["chuva"])
    hist_satelite.append(dados["satelite"])

    if risco == "NORMAL":
        hist_risco.append(0)
    elif risco == "ATENCAO":
        hist_risco.append(1)
    else:
        hist_risco.append(2)

    # remove o valor mais antigo se passar do limite
    if len(hist_nivel) > HISTORICO:
        hist_nivel.pop(0)
        hist_chuva.pop(0)
        hist_satelite.pop(0)
        hist_risco.pop(0)

    x = list(range(len(hist_nivel)))

    # --- grafico 1: nivel da agua ---
    ax1 = axs[0]
    ax1.clear()
    ax1.set_facecolor("#161b22")
    ax1.plot(x, hist_nivel, color="#58a6ff", linewidth=2)
    ax1.axhline(100, color="yellow", linestyle="--", linewidth=1, label="Atencao (100cm)")
    ax1.axhline(200, color="red",    linestyle="--", linewidth=1, label="Critico (200cm)")
    ax1.set_title("Nivel da Agua (cm)", color="white")
    ax1.set_ylim(0, 300)
    ax1.tick_params(colors="white")
    ax1.legend(fontsize=7, facecolor="#161b22", labelcolor="white")
    for sp in ax1.spines.values():
        sp.set_edgecolor("#30363d")

    # --- grafico 2: chuva local vs satelite ---
    ax2 = axs[1]
    ax2.clear()
    ax2.set_facecolor("#161b22")
    ax2.plot(x, hist_chuva,    color="#79c0ff", linewidth=2, label="Local (mm/h)")
    ax2.plot(x, hist_satelite, color="#f0883e", linewidth=2, label="Satelite (mm/h)")
    ax2.set_title("Chuva: Local vs Satelite", color="white")
    ax2.tick_params(colors="white")
    ax2.legend(fontsize=7, facecolor="#161b22", labelcolor="white")
    for sp in ax2.spines.values():
        sp.set_edgecolor("#30363d")

    # --- grafico 3: historico de alertas ---
    ax3 = axs[2]
    ax3.clear()
    ax3.set_facecolor("#161b22")
    for i in range(len(hist_risco)):
        if hist_risco[i] == 0:
            cor = "#3fb950"
        elif hist_risco[i] == 1:
            cor = "#d29922"
        else:
            cor = "#f85149"
        ax3.bar(i, 1, color=cor, width=1.0, linewidth=0)
    ax3.set_title("Historico de Alertas", color="white")
    ax3.set_yticks([])
    ax3.set_xlim(-0.5, HISTORICO - 0.5)
    ax3.tick_params(colors="white")
    for sp in ax3.spines.values():
        sp.set_edgecolor("#30363d")

    # titulo muda de cor conforme o risco atual
    if risco == "NORMAL":
        cor_titulo = "#3fb950"
    elif risco == "ATENCAO":
        cor_titulo = "#d29922"
    else:
        cor_titulo = "#f85149"

    fig.suptitle(
        f"FloodWatch Orbital  |  Risco: {risco}  |  {dados['horario']}",
        fontsize=12, fontweight="bold", color=cor_titulo
    )


ani = animation.FuncAnimation(fig, atualizar, interval=1000, cache_frame_data=False)

if __name__ == "__main__":
    print("Abrindo dashboard...")
    plt.show()
