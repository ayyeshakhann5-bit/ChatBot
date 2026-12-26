from functools import lru_cache

import whisper

@lru_cache(maxsize=1)
def get_whisper_model():
  return whisper.load_model("base",device="cpu")

def transcribe_audio(file_path:str) ->str:
  model=get_whisper_model()
  
  result=model.transcribe(
    file_path,
    fp16=False
  )
  
  return result["text"].strip()

