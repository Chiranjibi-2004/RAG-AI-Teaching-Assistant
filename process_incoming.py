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

df = joblib.load('embedding.joblib')

incoming_query = input("Ask a question : ")
question_embedding =create_embeddings([incoming_query])[0]
# print(question_embedding)


# Find similarities of question_embedding with other embeddings

similarities = cosine_similarity(np.vstack(df['embedding']),[question_embedding]).flatten()
# print(similarities)
# print(len(similarities))
top_results = 30
max_index = similarities.argsort()[::-1][0:top_results]
# print(max_index)
new_df = df.loc[max_index]
# print(new_df[["title","number","text"]])

for index,item in new_df.iterrows():
    print(index,item["title"],item["number"],item["text"],item["start"],item["end"])