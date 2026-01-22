import pandas as pd
import numpy as np

def clean_data(input_file='../data/raw_sample.csv', output_file='../data/cleaned_sample.csv'):
    df = pd.read_csv(input_file)
    df['DateListed'] = pd.to_datetime(df['DateListed'])
    df = df.drop_duplicates()
    df = df[(df['Price'] >= 500) & (df['Price'] <= 10000)]
    df.to_csv(output_file, index=False)
    print("Data cleaned and saved!")

if __name__ == "__main__":
    clean_data()