import pyttsx3

# Initialize the TTS engine
engine = pyttsx3.init()

# Set voice rate (optional)
engine.setProperty("rate", 170)  

# Set volume (optional)
engine.setProperty("volume", 1.0)  

# Get available voices (male/female)
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)  

# Take input from user
text = input("Enter the text you want to convert to speech: ")

# Convert text to speech
engine.say(text)

# Run the speech engine
engine.runAndWait()
