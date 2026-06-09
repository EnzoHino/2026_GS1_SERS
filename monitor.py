import random
import time
from datetime import datetime

# limites de risco
NIVEL_ATENCAO = 100
NIVEL_CRITICO = 200
CHUVA_ATENCAO = 30
CHUVA_CRITICO = 60

# valores atuais dos sensores (mudam a cada leitura)
nivel_agua  = 60.0
chuva       = 10.0
satelite    = 12.0
umidade     = 55.0
temperatura = 26.0


def gerar_dados():
    global nivel_agua, chuva, satelite, umidade, temperatura

    # chuva varia um pouco a cada leitura
    chuva = chuva + random.uniform(-3, 3)
    if chuva < 0:
        chuva = 0
    if chuva > 90:
        chuva = 90

    # dado do satelite varia junto com a chuva
    satelite = satelite + random.uniform(-4, 4)
    if satelite < 0:
        satelite = 0
    if satelite > 120:
        satelite = 120

    # se esta chovendo, o nivel da agua sobe; se nao, drena devagar
    if chuva > 30:
        nivel_agua = nivel_agua + random.uniform(1, 6)
    else:
        nivel_agua = nivel_agua - random.uniform(0, 2)
    if nivel_agua < 0:
        nivel_agua = 0
    if nivel_agua > 280:
        nivel_agua = 280

    # umidade do solo sobe com chuva e seca devagar
    if chuva > 20:
        umidade = umidade + random.uniform(0, 1.5)
    else:
        umidade = umidade - random.uniform(0, 0.5)
    if umidade < 30:
        umidade = 30
    if umidade > 100:
        umidade = 100

    # temperatura muda muito pouco a cada segundo
    temperatura = temperatura + random.uniform(-0.3, 0.3)
    if temperatura < 18:
        temperatura = 18
    if temperatura > 38:
        temperatura = 38

    # modulo fica offline raramente
    if random.random() > 0.05:
        modulo = "ONLINE"
    else:
        modulo = "OFFLINE"

    dados = {
        "nivel_agua":   round(nivel_agua, 1),
        "chuva":        round(chuva, 1),
        "temperatura":  round(temperatura, 1),
        "satelite":     round(satelite, 1),
        "umidade_solo": round(umidade, 1),
        "modulo":       modulo,
        "horario":      datetime.now().strftime("%H:%M:%S")
    }

    return dados


def classificar_risco(dados):
    if dados["nivel_agua"] >= NIVEL_CRITICO or dados["chuva"] >= CHUVA_CRITICO:
        return "CRITICO"
    elif dados["nivel_agua"] >= NIVEL_ATENCAO or dados["chuva"] >= CHUVA_ATENCAO:
        return "ATENCAO"
    else:
        return "NORMAL"


def acao(risco):
    if risco == "CRITICO":
        return "EMERGENCIA - Evacuacao em andamento. Defesa Civil notificada."
    elif risco == "ATENCAO":
        return "Alerta enviado as equipes de campo."
    else:
        return "Monitoramento ativo. Sem intervencao necessaria."


def mostrar(dados, risco):
    if risco == "NORMAL":
        cor = "\033[92m"
    elif risco == "ATENCAO":
        cor = "\033[93m"
    else:
        cor = "\033[91m"
    reset = "\033[0m"

    print("\n" + "=" * 50)
    print(f"  FloodWatch Orbital  |  {dados['horario']}")
    print("=" * 50)
    print(f"  Nivel da Agua  : {dados['nivel_agua']} cm")
    print(f"  Chuva Local    : {dados['chuva']} mm/h")
    print(f"  Temperatura    : {dados['temperatura']} C")
    print(f"  Satelite       : {dados['satelite']} mm/h")
    print(f"  Umidade Solo   : {dados['umidade_solo']} %")
    print(f"  Modulo         : {dados['modulo']}")
    print("-" * 50)
    print(f"  RISCO : {cor}{risco}{reset}")
    print(f"  ACAO  : {acao(risco)}")
    print("=" * 50)


if __name__ == "__main__":
    print("Iniciando FloodWatch Orbital...")
    print("Pressione Ctrl+C para parar.\n")
    try:
        while True:
            dados = gerar_dados()
            risco = classificar_risco(dados)
            mostrar(dados, risco)
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nSistema encerrado.")
