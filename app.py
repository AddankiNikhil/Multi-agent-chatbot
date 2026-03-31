import streamlit as st 
import os
from voice_generator import audio_saver
from communicator import classify_input,groq_whisper
from app_handler import open_application
AUDIO_DIR = "Audio_content"
# from gesture_recognizer import *

def intializer():
    """
    The initialize method is the main method of the primary app
    which initializes the chat window and the audio input and text input.
    """
    st.sidebar.title("Multi Modal Virtual Assistant 🤖")
    # initialize the chat window
    if "messages" not in st.session_state:
        st.session_state.messages=[]
    
    # initialize count variable for audio file saving and processing
    if "count" not in st.session_state:
        st.session_state.count = 0
    
    # initializing the state of the chat window
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            if message["type"] == "text":
                st.markdown(message["content"])
            elif message["type"] == "audio":
                st.audio(message["content"], format="audio/wav")
    
    # an input element to take prompt from user    
    prompt=st.chat_input("What's up!") 
    # prompt processing
    if prompt:            
        with st.chat_message('user'):
            st.markdown(prompt)
        st.session_state.messages.append({'role':"user","content":prompt,"type":"text"})  
        with st.spinner("Assistant is typing...",show_time=True):
            # response=gorq_api(prompt)
            resp=classify_input(prompt)
            if resp["type"]=="command":
                resp_audio_location=open_application(resp["response"])
                with st.chat_message("assistant"):
                    st.audio(resp_audio_location, format="audio/wav")
                st.session_state.messages.append({"role": "assistant", "content": resp_audio_location, "type": "audio"})
            else:
                with st.chat_message("assistant"):
                    st.markdown(resp["response"])
                st.session_state.messages.append({'role':"assistant","content":resp["response"],"type":"text"}) 

    # Define the audio file path based on count
    user_audio_file = os.path.join(AUDIO_DIR, f"audio_user_{st.session_state.count + 1}.wav")

    # Show the audio input only if no audio has been recorded
    if "audio_received" not in st.session_state:
        st.session_state.audio_received = False  # Flag to track if audio is recorded

    if not st.session_state.audio_received:
        audio = st.audio_input("Record your need", label_visibility='collapsed')

        if audio:
            # Save the recorded audio
            with open(user_audio_file, "wb") as file:
                file.write(audio.read())

            # Store the audio message in session state
            st.session_state.messages.append({'role': "user", "content": user_audio_file, "type": "audio"})

            with st.chat_message("user"):
                st.audio(user_audio_file, format="audio/wav")

            with st.spinner("analyzing Audio just a ssec ....",show_time=True):
                resp=groq_whisper(user_audio_file)
            if resp["type"]=="command":
                resp_audio_location=open_application(resp["response"])
                with st.chat_message("assistant"):
                    st.audio(resp_audio_location, format="audio/wav")
                st.session_state.messages.append({"role": "assistant", "content": resp_audio_location, "type": "audio"})
                # with st.chat_message("assistant"):
                    # st.audio(resp_audio_location, format="audio/wav")
            else:    
                response_audio_location=os.path.join(AUDIO_DIR, f"audio_assistant_{st.session_state.count + 1}.wav")
                audio_saver(resp["response"],response_audio_location)
                st.session_state.messages.append({"role": "assistant", "content": response_audio_location, "type": "audio"})
                with st.chat_message("assistant"):
                    st.audio(response_audio_location, format="audio/wav")

            # Mark that audio has been received and increment count
            st.session_state.audio_received = True
            st.session_state.count += 1  # Increment count for unique file names

    # Add a reset button to enable re-recording
    if st.session_state.audio_received:
        if st.button("Record Again"):
            st.session_state.audio_received = False  # Reset the flag
            # st.write(st.session_state.audio_recieved)

if __name__=="__main__":
    intializer()
    # start_gesture_detection()