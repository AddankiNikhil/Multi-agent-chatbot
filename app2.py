import streamlit as st
# from src.helper import voice_input, llm_model_audio, llm_model_image, llm_model_video, text_to_speech
import os
from communicator import groq_whisper,llm_model_image,voice_input
from voice_generator import audio_saver
# from gesture_recognizer.rec import recognizer
from app_handler import open_application

def main():
  
    st.title("Multilingual AI Assistant")
    AUDIO_DIR="Audio_content"
    st.sidebar.title("Select Model")
    if "messages" not in st.session_state:
        st.session_state.messages=[]
    
    # initialize count variable for audio file saving and processing
    if "count" not in st.session_state:
        st.session_state.count = 0
    model_choice = st.sidebar.radio("Choose Model", ("Voice chat", "Image and Text"))
    
    user_audio_file = os.path.join(AUDIO_DIR, f"audio_user_{st.session_state.count + 1}.wav")

    if model_choice == "Voice chat":
        # if st.button("Ask me anything"):
        if "audio_recieved" not in st.session_state:
            st.session_state.audio_recieved = False  # Flag to track if audio is recorded
        if not st.session_state.audio_recieved:
                audio = st.audio_input("Record your need", label_visibility='visible')
                if audio:
                    # Save the recorded audio
                    with open(user_audio_file, "wb") as file:
                        file.write(audio.read())
                                
                        text = groq_whisper(user_audio_file)
                        if text['type']=='normal_prompt':
                        # response =classify_input(text) 
                            response_audio_location=os.path.join(AUDIO_DIR, f"audio_assistant_{st.session_state.count + 1}.wav")
                            audio_saver(text["response"],response_audio_location)

                            audio_file = open(response_audio_location, "rb")
                            audio_bytes = audio_file.read()

                            st.text_area(label="Response:", value=text["response"], height=250)
                            st.audio(audio_bytes)
                            st.download_button(label="Download Speech",
                                            data=audio_bytes,
                                            file_name=response_audio_location,
                                            mime="audio/mp3")
                        elif text['type']=='command':
                            st.text_area(label="Response:", value=text["response"], height=250)
                            open_application(text['response'])
                        else:
                            st.text_area(label="Response:", value=text["response"], height=250)
    elif model_choice == "Image and Text":
        uploaded_file = st.file_uploader("Upload Image", type=['jpg', 'jpeg', 'png'], key="image_uploader")
        if uploaded_file is not None:
            image_path = f"temp_image.{uploaded_file.type.split('/')[1]}"
            with open(image_path, "wb") as f:
                f.write(uploaded_file.getvalue())
            
            user_text = st.text_input("Enter your query:")
            if "text1" not in st.session_state:
                st.session_state.text1 = ""

            if st.button("Ask me anything", key="voice_button"):
                with st.spinner("Listening..."):
                    st.session_state.text1 = voice_input()  # Capture voice input
            
            final_query = f"{st.session_state.text1} and {user_text}" if st.session_state.text1 else user_text
                
            st.write("Final query:", final_query)
            if st.button("Generate Response", key="generate_button"):
                response = llm_model_image(final_query, image_path)
                response_clean = response.replace('*', '')
                st.text_area(label="Response:", value=response_clean, height=350)
                audio_saver(response_clean,"Processing_data\speech.wav")  # Generate speech from text response
                st.audio(open("Processing_data\speech.wav", "rb").read(), format='audio/wav')  # Play the generated speech
                st.download_button(label="Download Speech", data=open("Processing_data\speech.wav", "rb").read(), file_name="speech.wav")

if __name__ == "__main__":
    main()
    # recognizer()