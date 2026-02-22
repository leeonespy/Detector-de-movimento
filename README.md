# Detector-de-movimento


Sistema de detecção de movimento integrado ao Arduino via comunicação serial. O programa lê dados da porta COM em tempo real, soma os valores recebidos e exibe um gráfico de barras com Matplotlib, permitindo visualizar a quantidade de movimentos detectados de forma simples e dinâmica.

---

# 📘 README – Detector de Movimento (Arduino + Python)

## 📖 Sobre o Projeto

Este projeto realiza a leitura de dados enviados por um Arduino através da porta serial e apresenta, em tempo real, a quantidade de movimentos detectados.

O sistema acumula os valores recebidos e gera um gráfico para visualização simples do total de movimentos.

---

## ⚙️ Funcionalidades

* ✅ Comunicação serial com Arduino
* ✅ Leitura de dados em tempo real
* ✅ Soma acumulativa dos movimentos
* ✅ Visualização gráfica com Matplotlib
* ✅ Monitoramento contínuo

---

## 🛠️ Tecnologias Utilizadas

* Python 3
* PySerial
* Matplotlib
* Arduino

---

## 🔌 Requisitos

Instalar bibliotecas:

```bash
pip install pyserial matplotlib
```

Configurar corretamente a porta:

```python
ser = serial.Serial("COM4", 9600)
```

---

## 🚀 Como Executar

1. Conecte o Arduino ao computador.
2. Verifique a porta correta (COM).
3. Execute o script Python:

```bash
python nome_do_arquivo.py
```

---

## 📊 Funcionamento

* O Arduino envia sinais de movimento.
* O Python recebe e converte os dados.
* O sistema soma os valores recebidos.
* Um gráfico de barras mostra o total acumulado.

---

