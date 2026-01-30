# A Basic RAG-AI-Teaching-Assistant System

- This help to know where you teach a perticular subject .
- When you ask where you teach , It Return the 
timestamp and the tittle of this video .

## Requrements :
This project depends on the following libraries and models:

- **whisper** – OpenAI's speech recognition model
- **large-v2** – Whisper model variant
- **requests** – For making HTTP requests
- **pandas** – Data manipulation and analysis
- **scikit-learn (sklearn)** – Machine learning algorithms
- **numpy** – Numerical computations
- **subprocess** – Running system commands
- **ollama** – Local LLM serving framework
- **bge-m3** – Embedding model for text/vector search
- **llama3.2** – Large language model

## Note :
- whisper and large-v2 can be installed via openai/whisper.
- ollama must be installed separately from Ollama.
- Models like bge-m3 and llama3.2 are downloaded/managed via Ollama .



## How to Use :
### **Step 1** - Collect the videos
- Create a **'videos'** , **" audios "** & **" jsons "** folder .
- Move all your videos files to videos folder .
### **Step 2** - Convert to mp3
- Convert all the video files to mp3 by running the **" Video_to_mp3.py "**
### **Step 3** - Convert mp3 to jsons chunks
- Now write the json chunks by running the **" mp3_to_jsons.py "** 
- It create jsons chunks file in **jsons** folder .
### **Step 4** - Convert json files to vectors
- Run the **" read_chunks_&_embedded.py "** file to convert json files to DataFrame with embedding and save as **" embedding.joblib "** file .
### **Step 5** - Prompt to feed the LLM
- Now run the **" process_incoming.py "** .
- It read the joblib file and load it into the memory. Then create a prompt as per the user query and feed it to the LLM
- And the answer was printed in the **" response.txt "** file