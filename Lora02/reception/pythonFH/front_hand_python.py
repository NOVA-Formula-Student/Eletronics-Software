import sys
import random
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QGridLayout, QFrame
from PySide6.QtCore import Qt, QTimer
import pyqtgraph as pg

app = QApplication(sys.argv)

janela = QWidget()
janela.setStyleSheet("background-color: black;")
janela.resize(1000, 800)
layout = QVBoxLayout(janela)

def pintar(label, cor):
    label.setStyleSheet(f"font-size: 48px; font-weight: bold; color: {cor}; border: none;")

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

quadrado_vel, texto_vel = criar_quadrado("VELOCIDADE", "-- km/h")
quadrado_temp, texto_temp = criar_quadrado("TEMP. MOTOR", "-- ºC")
quadrado_apps, texto_apps = criar_quadrado("APPS", "-- %")
quadrado_trav, texto_trav = criar_quadrado("TRAVÃO", "--")
quadrado_bspd, texto_bspd = criar_quadrado("BSPD", "--")

grelha = QGridLayout()
grelha.addWidget(quadrado_vel, 0, 0)
grelha.addWidget(quadrado_temp, 0, 1)
grelha.addWidget(quadrado_apps, 0, 2)
grelha.addWidget(quadrado_trav, 1, 0)
grelha.addWidget(quadrado_bspd, 1, 1)
layout.addLayout(grelha)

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
    }

def atualizar():
    pacote = simular()

    texto_vel.setText(f"{pacote['velocidade']:.1f} km/h")
    texto_temp.setText(f"{pacote['temp_motor']:.1f} ºC")
    texto_apps.setText(f"{pacote['apps']:.0f} %")

    historico.append(pacote["velocidade"])
    if len(historico) > 100:
        historico.pop(0)
    curva.setData(historico)

    if pacote["temp_motor"] > 65:
        pintar(texto_temp, "red")
    else:
        pintar(texto_temp, "green")

    if pacote["travao"]:
        texto_trav.setText("LIGADO")
        pintar(texto_trav, "red")
    else:
        texto_trav.setText("DESLIGADO")
        pintar(texto_trav, "white")

    if pacote["bspd"]:
        texto_bspd.setText("OK")
        pintar(texto_bspd, "green")
    else:
        texto_bspd.setText("DISPARADO")
        pintar(texto_bspd, "red")

timer = QTimer()
timer.timeout.connect(atualizar)
timer.start(500)

janela.show()
sys.exit(app.exec())


