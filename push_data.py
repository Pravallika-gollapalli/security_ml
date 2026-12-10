import os
import sys
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

MONGODB_URL = os.getenv("MONGODB_URL")
import certifi
import pandas as pd
import pymongo

from networksecurity.exception.exeception import NetworkSecurityException

ca = certifi.where()

class NetworkDataExtract:
    def cv_to_json_convertor(self,file_path):
        try:
            data = pd.read_csv(file_path)
            return data.to_dict(orient="records")
        except Exception as e:
            raise NetworkSecurityException(e, sys) from e


    def insert_data_to_mongodb(self,records,database,collection):
        try:
            if not MONGODB_URL:
                raise RuntimeError(
                    "MONGODB_URL is not set in the environment or .env file."
                )
            with pymongo.MongoClient(MONGODB_URL, tlsCAFile=ca) as mongo_client:
                mongo_collection = mongo_client[database][collection]
                mongo_collection.insert_many(records)
            return len(records)
        except Exception as e:
            raise NetworkSecurityException(e, sys) from e


if __name__ == "__main__":
    file_path = Path(__file__).resolve().parent / "Network_Data" / "phisingData.csv"
    database = "PRAVALLIKAI"
    collection = "NetworkData"
    network_obj = NetworkDataExtract()
    records = network_obj.cv_to_json_convertor(file_path=file_path)
    print(records)
    inserted_count = network_obj.insert_data_to_mongodb(records, database, collection)
    print(inserted_count)



