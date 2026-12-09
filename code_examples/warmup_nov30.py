import pandas as pd
import numpy as np
class TemperatureData:
    def __init__(self, filename):
        self.data = pd.read_csv(filename)
        self.slope = None
        self.intercept = None
    def fit(self):
        time = self.data["time_s"]
        temperature = self.data["temperature_C"]
        self.slope, self.intercept = np.polyfit(time,temperature,1)
    def report_trend(self):
        if(self.slope > 0):
            return "temperature increasing"
        else:
            return "temperature decreasing"

experiment = TemperatureData("/home/jordan/Downloads/temp_data.csv")
experiment.fit()
print("Slope =", experiment.slope)
#print("Intercept =", experiment.intercept)
print(experiment.report_trend())
