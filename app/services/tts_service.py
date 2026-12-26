import subprocess
import tempfile
from pathlib import Path

def generate_speech(text:str)->Path:
  with tempfile.NamedTemporaryFile(
    suffix=".aiff",delete=False
  ) as temp_audio:
    audio_path=Path(temp_audio.name)
    
    
    try:
      subprocess.run(
        ["say","-o",str(audio_path),"-f","-"],
        input=text,
        text=True,
        check=True,
        timeout=120
      )
      
      return audio_path
    except Exception:
      audio_path.unlink(missing_ok=True)
      raise
      