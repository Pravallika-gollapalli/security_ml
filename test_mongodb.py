from pymongo import MongoClient
uri = "mongodb+srv://pravallikagollapalli2_db_user:<@password>@cluster0.baq7fxd.mongodb.net/"
client = MongoClient(uri)
try:
    client.admin.command("ping")
    print("Connected successfully")
    client.close()

except Exception as e:
    raise Exception(
        "The following error occurred: ", e)