from deepface import DeepFace
import cv2


def detect_mood():
    try:
        camera = cv2.VideoCapture(0)

        ret, frame = camera.read()

        camera.release()

        if not ret:
            return "Relax"

        result = DeepFace.analyze(
            frame,
            actions=["emotion"],
            enforce_detection=False,
            detector_backend="opencv",
            silent=True
        )

        mood = result[0]["dominant_emotion"]

        print("Real Emotion:", mood)

        if mood == "happy":
            return "Adventure"

        elif mood == "sad":
            return "Relax"

        elif mood == "neutral":
            return "Nature"

        elif mood == "fear":
            return "Adventure"

        elif mood == "surprise":
            return "Adventure"

        elif mood == "angry":
            return "Solo"

        elif mood == "disgust":
            return "Nature"

        else:
            return "Nature"

    except Exception as e:
        print("Mood Detection Error:", e)
        return "Relax"