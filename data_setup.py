import pandas as pd
import sqlite3

def fetch_and_save_data():
    print("Fetching remote data...")
    # Dataset: Restaurant tips (total_bill, tip, sex, smoker, day, time, size)
    data_url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"
    
    # Read CSV into a DataFrame
    df = pd.read_csv(data_url)
    
    # Establish connection to SQLite database
    connection = sqlite3.connect("restaurant.db")
    
    # Save the data into a table named 'sales'
    df.to_sql("sales", connection, if_exists="replace", index=False)
    connection.close()
    
    print("Process completed: restaurant.db created successfully.")

if __name__ == "__main__":
    fetch_and_save_data()