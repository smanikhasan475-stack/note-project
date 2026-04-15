import streamlit as st
from api_calling import note,Audio_Transcription,quiz 
from PIL import Image
st.title("Note Summery and Quiz Generator")
st.markdown("Upload upto 3 images to generate Note Summery and Quiz ")
st.divider()

with st.sidebar:
    st.header("Content")
    #image
    image=st.file_uploader("Upload the photo of your notes",
                     type=['jpg','jpeg','png'],accept_multiple_files=True)
    pil_img=[]
    for i in image:
       img=Image.open(i)
       pil_img.append(img)

    if image:
      if len(image)>3:
         st.error("You can't upload more than 3 photos")
         st.subheader("Your uploaded images")
      else:
           col=st.columns(len(image))
           for i,img in enumerate(image):
              with col[i]:st.image(img)
                
            

    #Difficulty
    select=st.selectbox("Enter the difficulty level",("Easy","Medium","Hard"),index=None)
    
    press=st.button("Click the button to initiate AI",type="primary")

if  press:
    if not image:
        st.error("Please upload your note")
    elif not select:
         st.error("You must select a difficulty")

    if image and select:
        #note
        with st.container(border=True):
          st.subheader("Note")
      
        with st.spinner("Ai is writing notes for you.."):
           generated_note=note(pil_img)   #Note function calling from api_calling
           st.markdown(generated_note)
            
          

        #Audio Transcription:must import above first
        with st.container(border=True):
          st.subheader("Audio Transcription")
          st.markdown("Your Audio Transcription will be shown here")

        with st.spinner("Ai is generating audio for you.."):
         audio=Audio_Transcription(generated_note)   #Audio_Transcription function calling from api_calling:must be import above first
         st.audio(audio)
        #Quiz
        with st.container(border=True):
          st.subheader(f"Quiz ({select} Level)")
          
        with st.spinner("Ai is generating quiz for you.."):
          quizes=quiz(pil_img,select)
          st.markdown(quizes)




