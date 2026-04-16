import pandas as pd

# Read CSV
data = pd.read_csv('../data/sample_data.csv')

# Calculate average score
avg_score = data['Score'].mean()

# Save result
with open('../results/output.txt', 'w') as f:
    f.write(f"Average Score: {avg_score}")
