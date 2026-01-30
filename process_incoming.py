import requests
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import joblib

def create_embeddings(texts_list):
    r = requests.post("http://localhost:11434/api/embed",json={
        "model":"bge-m3",
        "input":texts_list
    })

    embedding = r.json()["embeddings"]
    return embedding

def inference(prompt):
    r = requests.post("http://localhost:11434/api/generate", json={
        # "model": "deepseek-r1",
        "model": "llama3.2",
        "prompt": prompt,
        "stream": False
    })

    response = r.json()
    print(response)
    return response

df = joblib.load('embedding.joblib')

incoming_query = input("Ask a question : ")
question_embedding =create_embeddings([incoming_query])[0]
# print(question_embedding)


# Find similarities of question_embedding with other embeddings

similarities = cosine_similarity(np.vstack(df['embedding']),[question_embedding]).flatten()
# print(similarities)
# print(len(similarities))
top_results = 5
max_index = similarities.argsort()[::-1][0:top_results]
# print(max_index)
new_df = df.loc[max_index]
# print(new_df[["title","number","text"]])

prompt = f'''I am teaching python using 100 of code .Here are video subtitle chunks containing vodeo title ,video number ,start time in seconds,end time in seconds,the next at that time:

{new_df[["title","number","start","end","text"]].to_json(orient = 'records')}
----------------------------------------------------------------

"{incoming_query}"
User asked this question related to the video chunks, you have to answer where and how much content is taught in which video (in which video and at what timestamp) and guide the user to go to that particular video . If user asks unrelated question ,tell him that you can only answer questions related to the course
'''

with open ("prompt.txt","w") as f:
    f.write(prompt)

response = inference(prompt)["response"]
print(response)

with open ('response.txt','w') as f:
    f.write(response)
# for index,item in new_df.iterrows():
#     print(index,item["title"],item["number"],item["text"],item["start"],item["end"])
