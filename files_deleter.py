import os
def delete_old_audio_files(AUDIO_DIR):
    for file in os.listdir(AUDIO_DIR):
        file_path = os.path.join(AUDIO_DIR, file)
        if file.endswith(".wav"):  # Delete only WAV files
            os.remove(file_path)

# Call the function on every app reload
# delete_old_audio_files()


# def delete_old_audio_files(keep_last_n=5,AUDIO_DIR="Audio_Content"):
#     files = sorted(
#         [f for f in os.listdir(AUDIO_DIR) if f.endswith(".wav")], 
#         key=lambda x: os.path.getmtime(os.path.join(AUDIO_DIR, x))
#     )
#     for file in files[:-keep_last_n]:  # Keep only the last N files
#         os.remove(os.path.join(AUDIO_DIR, file))
if __name__ == "__main__":
    delete_old_audio_files("Audio_Content")