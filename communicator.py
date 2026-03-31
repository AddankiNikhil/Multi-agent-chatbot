import json
from groq import Groq

def classify_input(user_input):   
    client = Groq(api_key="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")

    prompt = f"""
You are a smart AI assistant named Mira.You are created By Students of R.V.R . Your job is to classify user inputs into two categories:
- "command": If the input is an instruction to open an application, website, or perform a system operation.
- "normal_prompt": If the input is a general question, conversational request, or informational query.

Always return a JSON object with:
- "type": Either "command" or "normal_prompt".
- "response": Your appropriate response.

### Examples:
User: open chrome  
Assistant:
{{
  "type": "command",
  "response": "open chrome"
}}

User: What is the capital of France?  
Assistant:
{{
  "type": "normal_prompt",
  "response": "The capital of France is Paris."
}}
User:What is current time?
Assistant:{
    {"type": "command", "response": "current time"}
}

User:What is current date?
Assistant:{
    {"type": "command", "response": "current date"}
}

User:What is the weather now?
Assistant:{
    {"type": "command", "response": "weather"}
}

User:How is my system battery?
Assistant:{
    {"type": "command", "response": "battery status"}
}
User:What is system usage Report?
Assistant:{
    {"type": "command", "response": "system info"}
}
User:What are news?
Assistant:{
    {"type": "command", "response": "latest news"}
}
User:shut down the system
Assistant:{
    {"type": "command", "response": "shutdown computer"}
}

User:restart the system
Assistant:{
    {"type": "command", "response": "restart computer"}
}

User: {user_input}  
Assistant:
"""

    messages = [{"role": "user", "content": prompt}]

    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        temperature=0.2,  # Lower temperature for more deterministic responses
        max_completion_tokens=512,
        top_p=1,
        stream=False
    )

    response_text = completion.choices[0].message.content  # Extract response text

    try:
        output = json.loads(response_text)  # Ensure JSON formatting
    except json.JSONDecodeError:
        output = {"type": "error", "response": "Failed to parse response."}

    return output

def gorq_api(query):
    """_summary_
        The groq_api method is used to translate the recieved text from the user into english language  
    Args:
        query (_str_): The text that needs to be translated into english

    Returns:
        _str_:returns the translated text 
    """
    client = Groq(api_key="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")
    messages = [
        {"role": "user", "content": query}
    ]
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        temperature=1,
        max_completion_tokens=1024,
        top_p=1,
        stream=True,
        stop=None,
    )
    res=""

    for chunk in completion:
        # print(chunk.choices[0].delta.content or "", end="")
        res+=(chunk.choices[0].delta.content or "")
    return res
    
def groq_whisper(audio_file_name):
    """The method groq_whisper takes the audio file's path 
    and convert's the file into english laguage and there after 
    sends it to the llama model for further processing of the text"""
    client = Groq(api_key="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")
    filename = audio_file_name

    with open(filename, "rb") as file:
        transcription = client.audio.transcriptions.create(
        file=(filename, file.read()),
        model="whisper-large-v3",
        response_format="verbose_json",
        )
        if transcription.language=="English":
            return classify_input(transcription.text)
        else:
            return classify_input(gorq_api("Translate this text to english" + transcription.text+"and just give me the translated text"))

def audio_to_text(audio_file_name):
    """The method groq_whisper takes the audio file's path 
    and convert's the file into english laguage and there after 
    sends it to the llama model for further processing of the text"""
    client = Groq(api_key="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")
    filename = audio_file_name

    with open(filename, "rb") as file:
        transcription = client.audio.transcriptions.create(
        file=(filename, file.read()),
        model="whisper-large-v3",
        response_format="verbose_json",
        )
        if transcription.language=="English":
            return transcription.text
        else:
            return gorq_api("Translate this text to english" + transcription.text+"and just give me the translated text")  
        
import google.generativeai as genai 
import PIL       
def llm_model_image(user_text,path):
    # genai.configure(api_key="AIzaSyD4goqhvUNHo-ChOVto2lv7LNIiiO2K0SA")
    genai.configure(api_key="AIzaSyAH_RUZxHFTYRBQ9F_hYa-tZSZxuNj6fsc")
    model = genai.GenerativeModel(model_name='gemini-1.5-flash')
    prompt1="""
    You are a helpful assistant named "Mira" developed by students. You are
    supposed to answer accurately and precisely to the user's 
    question and image .Now, the user query begins :
    """
    sample_file = PIL.Image.open(path)
    prompt = f"{prompt1}\n{user_text}"
    response = model.generate_content([prompt, sample_file])
    result = response.text
    
    return result    

import speech_recognition as sr
def voice_input():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Speak now...")
        audio = r.listen(source)
    try:
        text=r.recognize_google(audio)
        # print("you said: ", text)
        return text
    except sr.UnknownValueError:
        print("sorry, could not understand the audio")
    except sr.RequestError as e:
        print("could not request result from google speech recognition service: {0}".format(e))
  
# Example usage
# user_input = "shut the system down"
# result = classify_input(user_input)
# print(result)  # Expected output: {"type": "command", "response": "This is a system command. Execute 'start https://www.youtube.com/'."}
