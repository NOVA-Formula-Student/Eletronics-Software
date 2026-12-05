import sys
import random
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QHBoxLayout, QGridLayout, QFrame, QProgressBar
from PySide6.QtCore import Qt, QTimer
import pyqtgraph as pg

app = QApplication(sys.argv)

janela = QWidget()
janela.setStyleSheet("background-color: black;")
janela.resize(1300, 800)
layout = QVBoxLayout(janela)

def pintar(label, cor, tamanho=48):                      
    label.setStyleSheet(f"font-size: {tamanho}px; font-weight: bold; color: {cor}; border: none;")

def criar_quadrado(titulo, valor_inicial):
    quadrado = QFrame()
    quadrado.setStyleSheet("border: 2px solid #555555; border-radius: 12px;")
    caixa = QVBoxLayout(quadrado)

    label_titulo = QLabel(titulo)
    label_titulo.setAlignment(Qt.AlignCenter)
    label_titulo.setStyleSheet("font-size: 20px; color: #aaaaaa; border: none;")

    label_valor = QLabel(valor_inicial)
    label_valor.setAlignment(Qt.AlignCenter)
    pintar(label_valor, "white")

    caixa.addWidget(label_titulo)
    caixa.addWidget(label_valor)
    return quadrado, label_valor

def pintar_luz(bolinha, cor):
    bolinha.setStyleSheet(f"background-color: {cor}; border: none; border-radius: 30px;")

def criar_luz(titulo):
    quadrado = QFrame()
    quadrado.setStyleSheet("border: 2px solid #555555; border-radius: 12px;")
    caixa = QVBoxLayout(quadrado)

    label_titulo = QLabel(titulo)
    label_titulo.setAlignment(Qt.AlignCenter)
    label_titulo.setStyleSheet("font-size: 20px; color: #aaaaaa; border: none;")

    bolinha = QLabel()
    bolinha.setFixedSize(60, 60)
    pintar_luz(bolinha, "gray")

    caixa.addWidget(label_titulo)
    caixa.addWidget(bolinha, alignment=Qt.AlignCenter)
    return quadrado, bolinha

def criar_barra(titulo):
    quadrado = QFrame()
    quadrado.setStyleSheet("border: 2px solid #555555; border-radius: 12px;")
    caixa = QVBoxLayout(quadrado)

    label_titulo = QLabel(titulo)
    label_titulo.setAlignment(Qt.AlignCenter)
    label_titulo.setStyleSheet("font-size: 20px; color: #aaaaaa; border: none;")

    barra = QProgressBar()
    barra.setRange(0, 100)
    barra.setValue(0)
    barra.setTextVisible(False)
    barra.setFixedHeight(30)
    barra.setStyleSheet(
        "QProgressBar { border: 2px solid #555555; border-radius: 6px; background-color: #111111; }"
        "QProgressBar::chunk { background-color: red; border-radius: 4px; }"
    )

    caixa.addWidget(label_titulo)
    caixa.addWidget(barra)

    return quadrado, barra

def criar_roda(nome):                                   
    roda = QFrame()
    roda.setStyleSheet("border: 2px solid #555555; border-radius: 12px;")
    caixa = QVBoxLayout(roda)

    label_nome = QLabel(nome)
    label_nome.setAlignment(Qt.AlignCenter)
    label_nome.setStyleSheet("font-size: 16px; color: #aaaaaa; border: none;")

    label_vel = QLabel("-- km/h")
    label_vel.setAlignment(Qt.AlignCenter)
    pintar(label_vel, "white", 24)

    label_susp = QLabel("-- mm")
    label_susp.setAlignment(Qt.AlignCenter)
    pintar(label_susp, "yellow", 24)

    caixa.addWidget(label_nome)
    caixa.addWidget(label_vel)
    caixa.addWidget(label_susp)
    return roda, label_vel, label_susp

quadrado_vel, texto_vel = criar_quadrado("VELOCIDADE", "-- km/h")
quadrado_temp, texto_temp = criar_quadrado("TEMP. MOTOR", "-- ºC")
quadrado_apps, texto_apps = criar_quadrado("APPS", "-- %")
quadrado_trav, barra_trav = criar_barra("TRAVÃO")
quadrado_bspd, luz_bspd = criar_luz("BSPD")

grelha = QGridLayout()
grelha.addWidget(quadrado_vel, 0, 0)
grelha.addWidget(quadrado_temp, 0, 1)
grelha.addWidget(quadrado_apps, 0, 2)
grelha.addWidget(quadrado_trav, 1, 0)
grelha.addWidget(quadrado_bspd, 1, 1)

# NOVO: as quatro rodas
roda_fl, vel_fl, susp_fl = criar_roda("FL (frente esq.)")
roda_fr, vel_fr, susp_fr = criar_roda("FR (frente dir.)")
roda_rl, vel_rl, susp_rl = criar_roda("RL (trás esq.)")
roda_rr, vel_rr, susp_rr = criar_roda("RR (trás dir.)")

rodas = {
    "fl": (vel_fl, susp_fl),
    "fr": (vel_fr, susp_fr),
    "rl": (vel_rl, susp_rl),
    "rr": (vel_rr, susp_rr),
}

# NOVO: o carro visto de cima
carro = QWidget()
grelha_carro = QGridLayout(carro)

corpo = QLabel("CARRO")
corpo.setAlignment(Qt.AlignCenter)
corpo.setStyleSheet("font-size: 20px; color: #555555; border: 2px dashed #555555;")

grelha_carro.addWidget(roda_fl, 0, 0)
grelha_carro.addWidget(roda_fr, 0, 2)
grelha_carro.addWidget(roda_rl, 1, 0)
grelha_carro.addWidget(roda_rr, 1, 2)
grelha_carro.addWidget(corpo, 0, 1, 2, 1)

# NOVO: quadrados à esquerda, carro à direita
meio = QHBoxLayout()
meio.addLayout(grelha)
meio.addWidget(carro)
layout.addLayout(meio)

grafico = pg.PlotWidget(title="Velocidade")
grafico.setBackground("k")
curva = grafico.plot(pen="y")
layout.addWidget(grafico)

historico = []

def simular():
    return {
        "velocidade": random.uniform(0, 100),
        "temp_motor": random.uniform(40, 90),
        "apps": random.uniform(0, 100),
        "travao": random.choice([True, False]),
        "bspd": random.choice([True, True, True, False]),
        "vel_fl": random.uniform(0, 100),                
        "vel_fr": random.uniform(0, 100),
        "vel_rl": random.uniform(0, 100),
        "vel_rr": random.uniform(0, 100),
        "susp_fl": random.uniform(0, 50),
        "susp_fr": random.uniform(0, 50),
        "susp_rl": random.uniform(0, 50),
        "susp_rr": random.uniform(0, 50),
    }

def atualizar():
    pacote = simular()

    texto_vel.setText(f"{pacote['velocidade']:.1f} km/h")
    texto_temp.setText(f"{pacote['temp_motor']:.1f} ºC")
    texto_apps.setText(f"{pacote['apps']:.0f} %")

    for nome, (label_vel, label_susp) in rodas.items():  # NOVO
        label_vel.setText(f"{pacote['vel_' + nome]:.1f} km/h")
        label_susp.setText(f"{pacote['susp_' + nome]:.1f} mm")

    historico.append(pacote["velocidade"])
    if len(historico) > 100:
        historico.pop(0)
    curva.setData(historico)

    if pacote["temp_motor"] > 65:
        pintar(texto_temp, "red")
    else:
        pintar(texto_temp, "green")

    barra_trav.setValue(100 if pacote["travao"] else 0)

    if pacote["bspd"]:
        pintar_luz(luz_bspd, "green")
    else:
        pintar_luz(luz_bspd, "red")

timer = QTimer()
timer.timeout.connect(atualizar)
timer.start(500)

janela.show()
sys.exit(app.exec())


