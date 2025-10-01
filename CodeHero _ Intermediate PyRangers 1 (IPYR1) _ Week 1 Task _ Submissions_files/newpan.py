import pandas as pd
url = 'https://bit.ly/homes_data'
df_homes = pd.read_csv(url)

# Check the dimensions of the dataset.
df_homes.shape