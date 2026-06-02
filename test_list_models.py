from google import genai

client = genai.Client(api_key="AIzaSyDEmRLuxiuZLzd4cfzAmcdoSQLbyF-CQ2g")

models = client.models.list()

for m in models:
    print(m.name)