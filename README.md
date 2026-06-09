# FloodWatch Orbital

Sistema de monitoramento de enchentes urbanas que cruza dados orbitais (NASA/INPE simulados) com dados de sensores locais (Arduino simulado), classifica o risco em 3 níveis e exibe um dashboard em tempo real com matplotlib.

**Disciplina:** SERS — Soluções em Energias Renováveis e Sustentáveis | FIAP

---

## Estrutura do projeto

```
sers/
├── monitor.py       # Simulacao dos sensores + logica de risco + loop no console
├── dashboard.py     # Dashboard em tempo real com matplotlib
├── requirements.txt
└── README.md
```

## Pré-requisitos

- Python 3.10 ou superior
- pip

## Instalação

```bash
python -m pip install -r requirements.txt
```

## Execução

### Apenas o monitor no console

```bash
python monitor.py
```

### Dashboard gráfico (recomendado)

```bash
python dashboard.py
```

> O dashboard abre uma janela com 3 gráficos atualizados a cada segundo.
> Para encerrar, feche a janela ou pressione `Ctrl+C` no terminal.

---

## Níveis de risco

| Nível   | Cor      | Condição                                              | Ação automática                              |
|---------|----------|-------------------------------------------------------|----------------------------------------------|
| NORMAL  | Verde    | Nível < 100 cm e chuva < 30 mm/h                     | Monitoramento ativo, sem intervenção         |
| ATENCAO | Amarelo  | Nível >= 100 cm ou chuva >= 30 mm/h                  | Alerta enviado às equipes de campo           |
| CRITICO | Vermelho | Nível >= 200 cm ou chuva >= 60 mm/h                  | Evacuação + Defesa Civil notificada          |

## Variáveis monitoradas

| Variável         | Fonte          | Limite Atenção | Limite Crítico |
|------------------|----------------|----------------|----------------|
| Nível da água    | Sensor local   | 100 cm         | 200 cm         |
| Chuva local      | Sensor local   | 30 mm/h        | 60 mm/h        |
| Precipitação     | Satélite       | —              | —              |
| Umidade do solo  | Satélite       | —              | —              |
