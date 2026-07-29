from airflow.sdk import dag, task, asset
from pendulum import datetime
import os
from asset_13 import fetch_data

@asset(
    schedule = fetch_data,
   #this is opt but good to include for clasrity about the asset's
    uri = "/opt/airflow/logs/data/data_processed.txt",
    name = "process_data"
)

def process_data(self):



     # ensure the directory exist
     os.makedirs(os.path.dirname(self.uri),exist_ok = True)

     # simulate data processing by writing to a file 
     with open(self.uri,'w') as f:
          f.write(f"data processed successfully")

     print(f"data processed to {self.uri}")      