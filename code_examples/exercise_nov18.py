import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
data = pd.read_csv("sensor_data.csv")
print(data)
print(data.describe())
plt.plot(data["voltage_V"],data["signal_mV"],"o",label="data")
plt.xlabel("Voltage (V)")
plt.ylabel("Signal (mV)")
(m,b) = np.polyfit(data["voltage_V"],data["signal_mV"],1)
print("slope =",m)
print("intercept =",b)
data["prediction"] = (m*data["voltage_V"] + b)
plt.plot(data["voltage_V"],data["prediction"],label="linear model")
plt.legend()
plt.show()
data["residual"] = (data["signal_mV"] - data["prediction"])
print(data)
