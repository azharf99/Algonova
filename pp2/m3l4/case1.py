import pandas as pd
import missingno as msno
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

file_path = "pp2/m3l4/datasets/StudentsPerformance.csv"

data_frame  = pd.read_csv(file_path)

data_frame.head()
