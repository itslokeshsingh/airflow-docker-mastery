from airflow.sdk import dag, task, asset
from pendulum import datetime
import os

@asset(
    schedule = "@daily",
   #this is opt but good to include for clasrity about the asset's
    uri = "/opt/airflow/logs/data/data_extract.txt",
    name = "fetch_data"
)

def fetch_data(self):



     # ensure the directory exist
     os.makedirs(os.path.dirname(self.uri),exist_ok = True)

     # simulate data fetching by writing to a file 
     with open(self.uri,'w') as f:
          f.write(f"data fetched successfully")

     print(f"data written to {self.uri}")      