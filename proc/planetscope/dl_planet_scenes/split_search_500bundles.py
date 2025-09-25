

# import geopandas
import pandas as pd
import csv
import os




#-------------------
# Input CSV file path
input_file = "planet_img_ids.txt"
# Output directory for subfiles
output_dir = "subfiles"


# Create the output directory if it doesn't exist
os.makedirs(output_dir, exist_ok=True)

import shutil
# shutil.rmtree('subfiles')




#-------------------
# Function to split list into chunks
def chunks(lst, chunk_size):
    for i in range(0, len(lst), chunk_size):
        yield lst[i:i + chunk_size]




#-------------------
# Read the CSV file and extract data
with open(input_file, 'r') as file:
    df = file.read().split(',')
    # print(df)
    # Remove \n from codes
    df = [item.rstrip('\n') for item in df]
    # Read the CSV file into a pandas DataFrame
    # df = pd.read_csv(input_file)# header=None#.iloc[0]
    print(len(df))
    # # Split DataFrame into groups of 500 rows
    groups = list(chunks(df, 500))
    # print(groups)


# Write each group to a separate subfile
for i, group in enumerate(groups):
    print(len(group))
    subfile_path = os.path.join(output_dir, f"satus23_part_{i+1}.txt")

    with open (subfile_path, 'w') as fo:
         fo.write(','.join(str(i) for i in group))

print("Subfiles created successfully.")

