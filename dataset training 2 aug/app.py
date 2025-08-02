from datasets import load_dataset
import pandas as pd

# Load the dataset
ds = load_dataset("MrbBakh/Rotten_Tomatoes")

# Access the 'train' split
train_data = ds['train']

# Convert to Pandas DataFrame
df = pd.DataFrame(train_data)

# Save to CSV
df.to_csv("rotten_tomatoes.csv", index=False)

print("Full dataset saved to 'rotten_tomatoes.csv'")
