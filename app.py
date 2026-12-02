import asyncio
from pathlib import Path
from datetime import datetime
import streamlit as st
import edge_tts
from importlib.metadata import version, PackageNotFoundError

# Local, single-user text-to-speech app.
# Audio generation uses Microsoft's online Edge TTS service, so an internet
# connection is required even though the Streamlit app runs on your computer.

APP_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = APP_DIR / "generated_audio"
OUTPUT_DIR.mkdir(exist_ok=True)

VOICES = [
    "en-US-AriaNeural",
    "en-US-GuyNeural",
    "en-GB-LibbyNeural",
    "en-GB-RyanNeural",
    "en-AU-NatashaNeural",
    "en-AU-WilliamNeural",
    "en-IN-NeerjaNeural",
    "en-IN-PrabhatNeural",
    "en-KE-AsiliaNeural",
    "en-NG-EzinneNeural",
    "en-NG-AbeoNeural",
    "en-ZA-LeahNeural",
    "en-ZA-LukeNeural",
]

st.set_page_config(page_title="Pyfi – Local Voice Studio", page_icon="🎙️", layout="centered")

async def create_speech(text: str, voice: str, output_path: Path):
    speaker = edge_tts.Communicate(text=text, voice=voice)
    await speaker.save(str(output_path))

st.title("🎙️ Pyfi – Voice Studio")
st.caption("A simple, local text-to-speech app. No accounts, payments, subscriptions, or database.")

# The older Edge TTS releases use Microsoft's retired/blocked handshake and can
# fail with WebSocket HTTP 403. Require the release containing the protocol fix.
try:
    installed_edge_tts = version("edge-tts")
    version_parts = tuple(int(part) for part in installed_edge_tts.split(".")[:3])
    if version_parts < (7, 3, 0):
        st.error(
            f"Your edge-tts version is {installed_edge_tts}. Version 7.3.0 or newer "
            "is required to avoid the Microsoft WebSocket 403 error. Run: "
            "`python -m pip install --upgrade edge-tts`"
        )
except (PackageNotFoundError, ValueError):
    st.error("Could not determine the installed edge-tts version. Reinstall using requirements.txt.")


script = st.text_area(
    "Enter the text you want to convert to speech",
    height=220,
    placeholder="Type or paste your script here...",
)

voice = st.selectbox("Choose a voice", VOICES, index=0)
st.caption(f"Word count: {len(script.split()) if script.strip() else 0}")

if st.button("Generate audio", type="primary", use_container_width=True):
    if not script.strip():
        st.warning("Please enter some text first.")
    else:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = OUTPUT_DIR / f"voice_{timestamp}.mp3"
        try:
            with st.spinner("Generating your audio..."):
                asyncio.run(create_speech(script.strip(), voice, output_file))
            st.session_state["latest_audio"] = str(output_file)
            st.success("Audio generated successfully.")
        except Exception as exc:
            st.error(f"Audio generation failed: {exc}")
            if output_file.exists():
                output_file.unlink()

latest_audio = st.session_state.get("latest_audio")
if latest_audio:
    audio_path = Path(latest_audio)
    if audio_path.exists():
        st.subheader("Your generated audio")
        audio_bytes = audio_path.read_bytes()
        st.audio(audio_bytes, format="audio/mp3")
        st.download_button(
            "Download MP3",
            data=audio_bytes,
            file_name=audio_path.name,
            mime="audio/mpeg",
            use_container_width=True,
        )
    else:
        st.info("The previous audio file is no longer available. Generate it again.")

with st.expander("About this local version"):
    st.write(
        "The app itself runs on your computer and saves generated MP3 files "
        "inside the `generated_audio` folder. Text-to-speech is provided by "
        "Edge TTS, which requires an internet connection. The app does not "
        "create user accounts, store profiles, track word balances, process "
        "payments, or connect to MongoDB or Paystack."
    )
