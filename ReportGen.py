import pandas as pd
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--input_file', required=True, help='Path to the input file')
args = parser.parse_args()
input_file = args.input_file
data = pd.read_csv(input_file)
report = data.describe()
output_path = "C:/Users/dhAmo~/Downloads/r.csv"
report.to_csv(output_path)
print(f"Report generated: {output_path}")