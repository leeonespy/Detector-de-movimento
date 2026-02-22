#Detector de movimento
import matplotlib.pyplot as plt
import time
import serial 

ser = serial.Serial("COM4", 9600)
time.sleep(1)
dados = 0

while True:
    dados += int(ser.readline().decode().strip())
    print(dados)
    
    categorias = ["Movimentos"]
    valores = [dados]
    
    plt.bar(categorias, valores)
    plt.title("Detector de movimento", loc="center")
    plt.show()
    