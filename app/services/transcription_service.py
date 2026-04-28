# Note: faster-whisper requires CUDA/c++ binaries. For pure python dev, use standard whisper.
def transcribe_audio(file_path: str, language: str = "en"):
    try:
        from faster_whisper import WhisperModel
        model = WhisperModel("base", device="cpu", compute_type="int8")
        segments, info = model.transcribe(file_path, language=language)
        text = "".join([segment.text for segment in segments])
        return text
    except ImportError:
        return "Whisper model not installed. Please run: pip install faster-whisper"
    except Exception as e:
        raise Exception(str(e))