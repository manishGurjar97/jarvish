import pyaudio

# Initialize pyaudio and check for errors
try:
    p = pyaudio.PyAudio()
    print("PyAudio initialized successfully")
    p.terminate()
except Exception as e:
    print("Error initializing PyAudio:", e)
