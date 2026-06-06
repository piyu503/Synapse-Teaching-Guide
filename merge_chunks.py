#Chunks of 3 into one for better context for model to interpret
import os
import json
import math 

n=4

for file in os.listdir("jsons"):
    file_path=os.path.join("jsons",file)
    # print(file_path)
    with open(file_path,"r",encoding="utf-8") as f:
        data=json.load(f)
        new_chunks=[]
        total_chunks=len(data["Chunks"])
        # print(total_chunks)
        total_group=math.ceil(total_chunks/n)

        for i in range(total_group):
            start_idx=i*n
            end_idx=min((i+1)*n,total_chunks)
            
            chunk_group=data['Chunks'][start_idx:end_idx]
            # print(chunk_group)

            # with open(f"newjsons\\{file}","w")as k:
            new_chunks.append({
                "number":data["Chunks"][0]["number"],
                "title":chunk_group[0]["title"],
                "start":chunk_group[0]["start"],
                "end":chunk_group[-1]["end"],
                "text":" ".join(c["text"] for c in chunk_group)
                })   
        os.makedirs("newjsons",exist_ok=True)
        with open(os.path.join("newjsons",file),"w",encoding="utf-8") as f:
            json.dump({"Chunks":new_chunks,"text":data["text"]},f,indent=4)
        
            
        