# convert video to mp3
import os 
import subprocess

files = os.listdir('videos')
for file in files:
    # print(file)
    tutorial_num = file.split(" - ")[1].split(" #")[1]
    tittle  = file.split(" - ")[0]
    # print(tutorial_num,tittle)
    subprocess.run(['ffmpeg','-i',f'videos/{file}',f'audios/{tutorial_num}_{tittle}.mp3'])