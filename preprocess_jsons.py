#Embedding mein vector ko pandas mein store kr rhe par large data ke liye VectorDatabase mein krenge
#Embeddings are numerical vector representations of data!!
#They allow machines to understand similarity between items.

import requests
import os
import json
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import joblib 
 
#requests lets your Python program talk to websites and APIs just like your browser does — but programmatically.
#APIs are bridge that lets two different software systems talk to each other — safely and in a structured way.


def create_embedding(text_list):
    # r=requests.post("http://localhost:11434/api/embeddings",json={ #Previously
    
    r=requests.post("http://localhost:11434/api/embed",json={
        "model":"bge-m3",   #same model
        "input":text_list   #yaha "input" hoga "prompt" ke jagah
    }
    )

    #request.post data bhej rha aur vector embedding le rha  
    
    embedding=r.json()["embeddings"]    #r.json-Converts response to Python dict

    return embedding

json_filename=os.listdir("C:\\Users\\jaisw\\Data science\\RAG Based Project\\newjsons")

#Yeh keval file ka name read krta hai !!
#print(json_filename)
my_dicts=[]
chunk_id=0

#ONE by one text ko embedd kr rha tha
# for j in json_filename:
#     with open(f"C:\\Users\\jaisw\\Data science\\RAG Based Project\\jsons\\{j}") as f:    #open mein directory btana padega!!
#         content=json.load(f)
#     for chunk in content["Chunks"]:
#         # print(chunk)
#         chunk_id+=1
#         chunk["embedding"]=create_embedding(chunk["text"])
#         my_dicts.append(chunk)
#     break

# ENUMERATE
# fruits = ["apple", "banana", "cherry"]
# for index, fruit in enumerate(fruits):
#     print(index, fruit) #Output: 0 apple
                            #      1 banana   ...


for j in json_filename:
    with open(f"C:\\Users\\jaisw\\Data science\\RAG Based Project\\newjsons\\{j}") as f:    #open mein directory btana padega!!
        content=json.load(f)
    embedding = create_embedding([c["text"] for c in content["Chunks"]])  #creates list of all text in chunks
    # embedding = create_embedding([c["text"] for c in content])

    print(f"Creating embedding for {j}")

    for i,chunk in enumerate(content["Chunks"]):  #enumerate dictionary wise i create krega
    # for i,chunk in enumerate(content):
        # print(chunk)
        # my_dicts=create_embedding(chunk["text"])
        chunk['id']=chunk_id
        chunk_id+=1
        chunk["embedding"]=embedding[i]  #embedding ke i'th ko embedding mein daal dega
        my_dicts.append(chunk)    

# print(my_dicts)
df=pd.DataFrame.from_records(my_dicts) #In Pandas, from_records() is a function used to create a DataFrame from a list of tuples, structured arrays, or a list of dictionaries.
# print(df)

# #Save this Dataframe!!
joblib.dump(df,"embedding.joblib")   #joblib-model ko store krata hai
#         # object   #filename


# incoming_query=input("Ask a Question:")
# question_embedding=create_embedding([incoming_query])[0]  #Bcz it gives list of list 
# # print(question_embedding)



# # print(np.vstack(df['embedding'].values))  #Converts list into 2D array
# # print(np.vstack(df['embedding']).shape)   



# #Finding similarities
# similarities=cosine_similarity(np.vstack(df['embedding'].values),[question_embedding]).flatten()  #needs 2D array
# print(similarities)   

# max_index=similarities.argsort()[-1:-4:-1]  #Gives index of top 3 
# print(max_index)

# df_new=df.iloc[max_index]        #Why loc also works ??
# print(df_new[["number","title","text"]])





# print(df)
# print(my_dicts)



# a=create_embedding(["I am going to become the most richest person in this world","hello my cat is good"])
# print(a)