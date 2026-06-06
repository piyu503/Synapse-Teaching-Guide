#converts videos to mp3
import os
import subprocess

#ffmpeg is a tool used for audio,video and streaming

files=os.listdir("Videos")  #Reads all files
# print(files)
for f in files:
    # print(f)
    file_name=f.split("- Tu")[0]
    # print(file_name)
    file_number=f.split("- C")[0].split("Tutorial ")[1]
    # print(file_number)

    subprocess.run(["ffmpeg","-i",f"Videos/{f}",f"Audio/{file_number}_{file_name}.mp3"])  #Terminal ko open krta hai 
                        
    #subprocess.run() that lets your Python code run system commands or external programs — just like typing them in the terminal or command prompt.                                      
    #Jaise powershell meinn likhte the IP