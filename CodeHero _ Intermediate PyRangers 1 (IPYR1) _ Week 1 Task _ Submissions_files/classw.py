import pandas as pd
import matplotlib.pyplot as plt  # Required for plotting

# Create a DataFrame
data = 'csvvvvv.txt'
df = pd.DataFrame(data)

# Plotting
df.plot(x='City', y='Population', kind='bar')
plt.show()  # Show the plot
