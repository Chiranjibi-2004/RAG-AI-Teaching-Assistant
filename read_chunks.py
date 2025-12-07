# read chunks and create embeddings

import requests
import os
import json
import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

# embeddings
def create_embeddings(texts_list):
    r = requests.post("http://localhost:11434/api/embed",json={
        "model":"bge-m3",
        "input":texts_list
    })

    # print(r.json())
    embedding = r.json()["embeddings"]
    return embedding

# read jsons

jsons = os.listdir("jsons")  # List all the jsons
my_dicts =[]
chunk_id =0

for json_file in jsons:
    with open (f"jsons/{json_file}") as f:
        content = json.load(f)
    print(f"Creating embedding for {json_file}")
    embeddings = create_embeddings([c['text'] for c in content['chunks']])     #List of all the chunks text


    for i,chunk in enumerate(content["chunks"]):
        chunk['chunk_id'] = chunk_id
        chunk['embedding'] = embeddings[i]    # create_embeddings(chunk['text'])
        chunk_id += 1
        my_dicts.append(chunk)
        if i==10:    # read 5 chunks for now
            break
    break
        
# print(my_dicts)

df =pd.DataFrame.from_records(my_dicts)
# print(df)

incoming_query = input("Ask a question : ")
question_embedding =create_embeddings([incoming_query])[0]
# print(question_embedding)


# Find similarities of question_embedding with other embeddings

similarities = cosine_similarity(np.vstack(df['embedding']),[question_embedding]).flatten()
print(similarities)
top_results = 3
max_index = similarities.argsort()[::-1][0:top_results]
print(max_index)
new_df = df.loc[max_index]
print(new_df[["title","number","text"]])