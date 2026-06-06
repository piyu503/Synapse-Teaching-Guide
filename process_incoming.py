import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import joblib
import requests
import json
from openai import OpenAI

#Ollama ka use kr rhe for embedding 

def create_embedding(text_list):
    # r=requests.post("http://localhost:11434/api/embeddings",json={ #Previously
    
    r=requests.post("http://localhost:11434/api/embed",json={
        "model":"bge-m3",   #same model
        "input":text_list   #yaha "input" hoga "prompt" ke jagah
    }
    )
    embedding=r.json()["embeddings"]
    return embedding

def inference(prompt):
    r=requests.post("http://localhost:11434/api/generate",json={
        "model":"llama3.2",
        "prompt":prompt,
        "stream":False
    }
    )
    response=r.json() 
    print(response)  #pura print krega inlcuding text
    return response


#Now, will use gpt5 instead of ollama llama 3.2 model

client=OpenAI(api_key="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")

def inferenceopen_ai(prompt):
    
    r= client.responses.create(
    model="gpt-5",
    input=prompt
    )
    return r.output_text



df=joblib.load("embedding.joblib")   #embedding ko call kiya 

incoming_query=input("Ask a Question:")
question_embedding=create_embedding([incoming_query])[0]  #Bcz it gives list of list 
# print(question_embedding)



# print(np.vstack(df['embedding'].values))  #Converts list into 2D array
# print(np.vstack(df['embedding']).shape)   



#Finding similarities
similarities=cosine_similarity(np.vstack(df['embedding'].values),[question_embedding]).flatten()  #needs 2D array
                                        #Vertical stack(2D)             #2D(bracket laga ke 2D mein convert kar diya)
# print(similarities)

max_index=similarities.argsort()[-1:-6:-1]  #Gives index of top 3 
# print(max_index)

df_new=df.iloc[max_index]        #Why loc also works ??
# print(df_new[["number","title","text"]])

prompt=f'''
I am teaching web development in my Sigma web development course. Here are video subtitle chunks containing video title, video number, start time in seconds, end time in seconds, the text at that time:
{df_new[["number","title","start","end","text"]].to_json(orient="records")}
-------------------
"{incoming_query}"
User asked this question related to course .You have to answer where the content is taught in which video(and at what timestamp).and guide the user to particular video.
if user asked unrelated question tell him that you can answer only related to course
'''
with open("prompt.txt","w") as f:
    f.write(prompt)

response=inference(prompt)["response"]
# response=inference(prompt)

with open("response.txt","w") as f:
    f.write(response)







# for index,item in df_new.iterrows():   #item contains data of rows 
#     print(index,item["title"],item["number"],item["text"],item["start"],item["end"],item["text"])