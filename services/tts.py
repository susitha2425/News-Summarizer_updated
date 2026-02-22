from gtts import gTTS

def text_to_speech(text):
    try:
        output_path = "static/audio/output.mp3"
        tts = gTTS(text=text)
        tts.save(output_path)
        return output_path
    except:
        return None