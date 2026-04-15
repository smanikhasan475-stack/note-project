import google.generativeai as genai
from dotenv import load_dotenv
from gtts import gTTS
import os,io

#Loading environmental variableS
load_dotenv()

apiKey=os.getenv("GEMINI_API_KEY")


#Install API Client
client=genai.Client(api_key= apiKey)

#Note Generator
def note(image):
    prompt="""Summerize the picture in note within 100 words.
    Make sure to add necessary markddown to differentiate different section and add ans in the last """
    
    response=client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[image,prompt]
    )
    return response.text

#Audio Generator
def Audio_Transcription(text):
    speech=gTTS(text=text,lang='en',slow=False)
    audio_buffer=io.BytesIO()
    speech.write_to_fp(audio_buffer)
    audio_buffer.seek(0)
    return audio_buffer

    
#Quiz Generator
def quiz(image,difficulty):
    prompt=f"""Generate 3 quizes based on {difficulty}.Make sure to add markdown to differentiate the options"""
    
    response=client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[image,prompt]
    )
    return response.text