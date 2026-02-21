import numpy as np
import sounddevice as sd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import tkinter as tk

# -----------------------------
# PARAMETRELER
# -----------------------------
fs = 8000          # Örnekleme frekansı (Nyquist sağlanıyor)
T = 0.3            # Süre (saniye)
N = int(fs * T)    # Örnek sayısı

# -----------------------------
# DTMF FREKANS TABLOSU
# -----------------------------
dtmf = {
    "1": (697,1209), "2": (697,1336), "3": (697,1477), "A": (697,1633),
    "4": (770,1209), "5": (770,1336), "6": (770,1477), "B": (770,1633),
    "7": (852,1209), "8": (852,1336), "9": (852,1477), "C": (852,1633),
    "*": (941,1209), "0": (941,1336), "#": (941,1477), "D": (941,1633)
}

# -----------------------------
# GUI
# -----------------------------
root = tk.Tk()
root.title("DTMF Sinyal Sentezi")
root.geometry("750x800")
root.configure(bg="#2c3e50")

# -----------------------------
# Grafik Alanı
# -----------------------------
fig, ax = plt.subplots(2,1, figsize=(6,3))
canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack(pady=10)

# -----------------------------
# SES + GRAFİK FONKSİYONU
# -----------------------------
def play_tone(key):

    f_low, f_high = dtmf[key]

    t = np.linspace(0, T, N, endpoint=False)

    signal = np.sin(2*np.pi*f_low*t) + np.sin(2*np.pi*f_high*t)

    # Normalizasyon
    signal = signal / 2

    # Sesi çal
    sd.play(signal, fs)

    # ---------------- TIME DOMAIN ----------------
    ax[0].clear()
    ax[0].plot(t[:400], signal[:400])
    ax[0].set_title(f"{key} Tuşu - Zaman Domaini")
    ax[0].set_xlabel("Zaman (s)")
    ax[0].set_ylabel("Genlik")
    ax[0].grid()

    # ---------------- FREQUENCY DOMAIN (FFT) ----------------
    fft_signal = np.fft.fft(signal)
    freqs = np.fft.fftfreq(len(signal), 1/fs)

    ax[1].clear()
    ax[1].plot(freqs[:N//2], np.abs(fft_signal[:N//2]))
    ax[1].set_title("Frekans Domaini (FFT)")
    ax[1].set_xlabel("Frekans (Hz)")
    ax[1].set_ylabel("Genlik")
    ax[1].set_xlim(0,2000)
    ax[1].grid()

    canvas.draw()

# -----------------------------
# TUŞ TAKIMI (DTMF MATRİSİ)
# -----------------------------

frame = tk.Frame(root, bg="#2c3e50")
frame.pack(pady=10)

row_freqs = [697, 770, 852, 941]
col_freqs = [1209, 1336, 1477, 1633]

keys = [
    ["1","2","3","A"],
    ["4","5","6","B"],
    ["7","8","9","C"],
    ["*","0","#","D"]
]

# Üstte sütun frekansları
for c in range(4):
    label = tk.Label(frame,
                     text=f"{col_freqs[c]} Hz",
                     font=("Arial",12,"bold"),
                     bg="#2c3e50",
                     fg="white")
    label.grid(row=0, column=c+1, padx=10, pady=5)

# Satır frekansları + butonlar
for r in range(4):

    # Sol tarafta satır frekansı
    row_label = tk.Label(frame,
                         text=f"{row_freqs[r]} Hz",
                         font=("Arial",12,"bold"),
                         bg="#2c3e50",
                         fg="white")
    row_label.grid(row=r+1, column=0, padx=10)

    # Tuşlar
    for c in range(4):
        key = keys[r][c]
        button = tk.Button(frame,
                           text=key,
                           width=6,
                           height=2,
                           font=("Arial",16,"bold"),
                           bg="#3498db",
                           fg="white",
                           activebackground="#1abc9c",
                           command=lambda k=key: play_tone(k))
        button.grid(row=r+1, column=c+1, padx=8, pady=8)

root.mainloop()