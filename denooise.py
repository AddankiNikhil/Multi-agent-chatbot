import librosa
import noisereduce as nr
import soundfile as sf

def denoise_audio(input_file, output_file):
    # Load audio file
    audio, sr = librosa.load(input_file, sr=None)  # Preserve original sample rate
    
    # Apply noise reduction
    denoised_audio = nr.reduce_noise(y=audio, sr=sr)
    
    # Save the cleaned audio
    sf.write(output_file, denoised_audio, sr)
    print(f"Denoised audio saved as: {output_file}")

# Example usage
input_audio = "input.wav"  # Replace with your file path
output_audio = "denoised_output.wav"
denoise_audio(input_audio, output_audio)
