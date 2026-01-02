import os
import pandas as pd

# STEP 1: Input file path
input_file = "input_data/raw_data.csv"

# STEP 2: Read the data
data = pd.read_csv(input_file)

# STEP 3: Clean the data
data = data.dropna()    # remove empty rows
data = data.drop_duplicates()  #remove duplicate rows

# STEP 4: Create output folder if not exists
output_folder = "output_data"
os.makedirs(output_folder, exist_ok=True)

# STEP 5: Save clean file
output_file = os.path.join(output_folder, "clean_data.csv")
data.to_csv(output_file, index=False)

# STEP 6: Success message
print("Data cleaned successfully! Cleaned file saved in output_data folder.")

