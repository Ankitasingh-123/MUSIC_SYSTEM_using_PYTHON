# mood_detector.py
import cv2
from fer import FER
import random
import webbrowser
import pyttsx3

# Quotes and playlists based on emotion
emotion_data = {
    "happy": {
        "quotes": [
            "Happiness is not by chance, but by choice.",
            "Smile, it's free therapy!"
        ],
        "playlist": "https://open.spotify.com/playlist/37i9dQZF1DXdPec7aLTmlC"
    },
    "sad": {
        "quotes": [
            "Tough times never last, but tough people do.",
            "This too shall pass."
        ],
        "playlist": "https://open.spotify.com/playlist/37i9dQZF1DX7qK8ma5wgG1"
    },
    "angry": {
        "quotes": [
            "For every minute you remain angry, you give up sixty seconds of peace of mind.",
            "Keep calm and carry on."
        ],
        "playlist": "https://open.spotify.com/playlist/37i9dQZF1DX6VdMW310YC7"
    },
    "neutral": {
        "quotes": [
            "Balance is not something you find, it’s something you create.",
            "Stay centered, stay focused."
        ],
        "playlist": "https://open.spotify.com/playlist/37i9dQZF1DXcBWIGoYBM5M"
    }
}

# Initialize webcam and emotion detector
cap = cv2.VideoCapture(0)
detector = FER(mtcnn=True)
print("Detecting mood... Press 'q' to exit")

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    emotion, score = detector.top_emotion(frame)
    if emotion:
        cv2.putText(frame, f"Mood: {emotion}", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.imshow("Mood Detector", frame)
    
    if cv2.waitKey(10) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

# Recommend based on last detected emotion
if emotion in emotion_data:
    selected_quote = random.choice(emotion_data[emotion]['quotes'])
    playlist_url = emotion_data[emotion]['playlist']

    print(f"\nDetected Mood: {emotion.capitalize()}\n")
    print(f"Quote: {selected_quote}")
    print(f"Playlist: {playlist_url}")

    # Text to speech
    engine = pyttsx3.init()
    engine.say(selected_quote)
    engine.runAndWait()

    # Open playlist in browser
    webbrowser.open(playlist_url)
else:
    print("Couldn't detect a recognizable emotion.")

  
