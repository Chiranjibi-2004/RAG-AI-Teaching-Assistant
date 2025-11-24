# converts audio to json text
import whisper
import json
import os

model = whisper.load_model("large-v2")

audios = os.listdir("audios")

for audio in audios: 
    if("_" in audio):
        number = audio.split("_")[0]
        title = audio.split("_")[1][:-4]
        print(number, title)
        result = model.transcribe(audio = f"audios/{audio}", 
        # result = model.transcribe(audio = "output.mp3", 
                              language="hi",
                              task="translate",
                              word_timestamps=False )

        chunks = []
        for segment in result["segments"]:
            chunks.append({"number":number,"title":title,"start":segment["start"] , "end":segment["end"] , "text" : segment["text"]})

        metadata = {"chunks":chunks , "text" :result["text"]}
        
        with open (f"jsons/{audio}.json","w") as f:
            json.dump(metadata,f)