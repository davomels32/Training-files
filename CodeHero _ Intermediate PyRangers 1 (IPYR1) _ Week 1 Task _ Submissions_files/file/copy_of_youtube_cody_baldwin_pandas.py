

# Load the pandas library.
import pandas as pd






# Read the CSV file into a pandas dataframe.
url = 'https://bit.ly/homes_data'
df_homes = pd.read_csv(url)

# Check the dimensions of the dataset.
df_homes.shape

# List the columns and their data types.
df_homes.info()

# Preview the first few records.
df_homes.head()

# Sort values in the data frame.
df_homes.sort_values('units', ascending=False)

# Select a specific set of rows by position.
df_homes.iloc[5:10]

# Select a specific set of rows and columns by position.
df_homes.iloc[5:10, 2:5]

# Select a specific set of rows and columns by position.
df_homes.iloc[:, [2,4,6]]

# Select rows that meet a certain criteria.
df_homes[df_homes.units > 800]

# Select a column in the dataset using its name.
df_homes['sale_price']

# Select a subset of columns using their names.
df_homes[['block', 'lot', 'sale_price']]

# Drop unnecessary columns.
df_homes = df_homes.drop(columns=['id', 'easement'])
df_homes.shape

# Rename a column.
df_homes = df_homes.rename(columns = {'borough':'district'})
df_homes.info()

# Convert selected columns into the appropriate data types.
df_homes['land_sqft'] = pd.to_numeric(df_homes['land_sqft'], errors='coerce')
df_homes['gross_sqft'] = pd.to_numeric(df_homes['gross_sqft'], errors='coerce')
df_homes['sale_price'] = pd.to_numeric(df_homes['sale_price'], errors='coerce')
df_homes.info()

# Determine if there are any null values.
df_homes.isnull().sum()

# Replace NULL values.
df_homes_filled = df_homes.fillna(500)
df_homes_filled[df_homes_filled.sale_price == 500].head()

# Drop the records with null values. (Be cautious.)
# df_homes_null = df_homes.dropna()
# df_homes_null.isnull().sum()

df_homes = df_homes.dropna()
df_homes.isnull().sum()

# Check to see if there are any duplicate records.
sum(df_homes.duplicated(df_homes.columns))

# Delete the duplicates.
df_homes = df_homes.drop_duplicates(df_homes.columns, keep='last')
sum(df_homes.duplicated(df_homes.columns))

# Generate descriptive stats for the numeric columns.
df_homes.describe()

# Remove homes with 0's in the sale price.
df_homes = df_homes[df_homes['sale_price'] > 0]
df_homes.shape

# Remove homes that have 0 as their "YEAR BUILT".
df_homes = df_homes[df_homes['year_built'] > 0]
df_homes.shape

# Create a column called "BUILDING AGE," which is more useful than "YEAR BUILT"
df_homes['building_age'] = 2022 - df_homes['year_built']
df_homes.head()

# Remove properties that have SQFT greater than 10,000.
df_homes = df_homes[df_homes['gross_sqft'] < 10000]
df_homes = df_homes[df_homes['land_sqft'] < 10000]
df_homes.shape

# Change the boroughs from a number to their actual name.
df_homes['district'] = df_homes['district'].replace([1, 2, 3, 4, 5],
                                                    ['Manhattan',
                                                     'Bronx',
                                                     'Brooklyn',
                                                     'Queens',
                                                     'Staten Island'])
df_homes['district'].head()

# Count frequencies in a categorical column.
# df_homes['neighborhood'].value_counts()
df_homes['district'].value_counts()

# Convert a categorical variable into dummy variables.
pd.get_dummies(df_homes['district'], columns=['district'], prefix='d')

# Randomly select two samples of 10 rows each.
sample1 = df_homes.sample(n=10)
sample2 = df_homes.sample(n=10)

# Append rows.
combined_sample = pd.concat([sample1, sample2])
combined_sample.shape



