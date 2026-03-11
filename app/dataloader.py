import dill
import pandas as pd

with open('data/best_pipe.pkl', 'rb') as file:
    pipe = dill.load(file)

with open('data/data_samples.csv', 'rb') as file:
    data = pd.read_csv(file)
