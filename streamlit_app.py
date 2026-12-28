import streamlit as st
import requests,base64,tempfile,subprocess
from pathlib import Path
st.set_page_config(
  page_title="Enterprise HR Assistant",
  page_icon="🎙️",
  layout="centered"
)

API_URL="http://127.0.0.1:8000/voice/chat"

st.title("🎙️ Enterprise HR Assistant")
st.write("Ask HR questions using your voice.")


  
token=st.text_input(
  "Employee access token",
  type="password",
  help="Enter your current JWT without the Bearer prefix."
)  

st.subheader("Ask a voice question")

recording=st.audio_input("Record your question")
uploaded=st.file_uploader(
  "Or upload an audio file",
  type=["mp4","mp3","wav","m4a"]
)

audio_file=recording if recording is not None else uploaded

if audio_file is not None:
  st.audio(audio_file.getvalue())
  
  
conversation_id=st.text_input("Enter conversation ID")  
  
if st.button("Send voice question",type="primary"):
  if not token.strip():
    st.warning("Enter your employee access token first.")
  elif audio_file is None:
    st.warning("Record or upload an audio file first.")
  else:
    headers={
      "Authorization":f"Bearer {token.strip()}"
    }  
    
    try:
      with st.spinner("Processing your HR question..."):
       
        response=requests.post(
          API_URL,
          headers=headers,
          files={
            "file":(
              audio_file.name,
              audio_file.getvalue(),
              audio_file.type
            )
          },
          data={"conversation_id": conversation_id.strip()},
          
          timeout=180
        )  
        
      if response.status_code in (401,403):
        st.error("Authentication failed. Check your token.")   
      elif not response.ok:
        st.error(
          f"API Error {response.status_code}:"
          f"{response.text[:500]}"
        )  

      else:
        data=response.json()
        st.session_state.voice_reply=data
        
    except requests.RequestException as exc:
      st.error(f"Could not reach the API:{exc}")
      
if "voice_reply" in st.session_state:
  reply=st.session_state.voice_reply
  
  st.subheader("Your question")
  st.write(reply.get("transcript",""))   
  
  st.subheader("HR Assistant")  
  st.write(reply.get("answer","")) 
  
  if reply.get("audio_base64"):
    audio_bytes=base64.b64decode(reply["audio_base64"])
    
    # Convert macOS AIFF to browser-friendly WAV.
    with tempfile.TemporaryDirectory() as temp_dir:
      source=Path(temp_dir) /"reply.aiff"
      target=Path(temp_dir) /"reply.wav"
      source.write_bytes(audio_bytes)
      
      try:
        subprocess.run(
          [
            "afconvert",
            "-f","WAVE",
            "-d","LEI16",
            str(source),
            str(target),
          ],
          check=True,
          capture_output=True,
        )
        
        st.audio(
          target.read_bytes(),
          format="audio/wav",
          autoplay=True
        )
        
      except subprocess.CalledProcessError:
        st.error("Could not convert the audio to WAV.")
          
              
