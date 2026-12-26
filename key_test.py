import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("SHOP_API_KEY")

if api_key is None:
    print("key not found. check your .env file. ")
else:
    print("key loaded. Length:", len(api_key))
 