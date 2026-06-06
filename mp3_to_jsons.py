import whisper 
import json
import os #for reading files

model=whisper.load_model("large-v3")  #for transcirbe 

#whisper is an automatic speech recognition (ASR) developed by openai 
#whisper is DL model 


audios=os.listdir("Audio")
# print(audios)

for audio in audios:
    if("_" in audio):
        number=audio.split("_")[0]
        title=audio.split("_")[1]
        print(number,title)
        
        #Chunks of each audio
        chunks=[]
        result=model.transcribe(audio="C:\\Users\\jaisw\\Data science\\RAG Based Project\\Audio\\Sample.mp3",
                            language="hindi",
                            task="translate",
                            word_timestamps=False)
        
        for seg in result["segments"]:
            chunks.append({"number":number,"title":title,"start":seg["start"],"end":seg["end"],"text":seg["text"]})
        
        chunks_with_metadata={"Chunks":chunks,"text":result["text"]} #aakhri mein pura text

        with open(f"C:\\Users\\jaisw\\Data science\\RAG Based Project\\jsons\\{audio}.json","w") as f:
            json.dump(chunks_with_metadata,f)

