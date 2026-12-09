import pandas as pd
import matplotlib.pyplot as plt
data = pd.read_csv("temperature_data.csv")
plt.plot(data["time_s"],data["temperature_C"],"o-")
plt.xlabel("Time (s)")
plt.ylabel("Temperature (C)")
plt.show()
