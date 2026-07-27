
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter, find_peaks, butter, filtfilt

# CSV laden
data = pd.read_csv("data_seb.csv")


# Zeit
time = data["PacketCounter"].values / 120.0   # bei 120 Hz
fs = 120.0                                    # Abtastfrequenz
dt = 1 / fs

# Sensorwerte

acc_x = data["Acc_X"].values
acc_y = data["Acc_Y"].values
acc_z = data["Acc_Z"].values

gyr_x = data["Gyr_X"].values
gyr_y = data["Gyr_Y"].values
gyr_z = data["Gyr_Z"].values

# Lowpass-Filter definieren

def lowpass_filter(signal, cutoff=2, fs=120, order=3):
    nyquist = 0.5 * fs
    normal_cutoff = cutoff / nyquist
    b, a = butter(order, normal_cutoff, btype="low")
    return filtfilt(b, a, signal)


# Sensorwerte filtern

acc_x_f = lowpass_filter(acc_x)
acc_y_f = lowpass_filter(acc_y)
acc_z_f = lowpass_filter(acc_z)




# Plotten der gefilterten Daten
plt.figure(figsize=(12, 10))

# Beschleunigung
plt.subplot(3, 1, 1)
plt.plot(time, acc_x_f, label="Acc X")
plt.plot(time, acc_y_f, label="Acc Y")
plt.plot(time, acc_z_f, label="Acc Z")
plt.title("Gefilterte Beschleunigung")
plt.ylabel("m/s²")
plt.grid()
plt.legend()
plt.xlim(10, 35)


plt.tight_layout()
plt.savefig("igls_Messrodel_gefiltert.png", dpi=300)
plt.show()