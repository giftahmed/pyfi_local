# Pyfi – Local Voice Studio

A simplified, single-user version of the uploaded Streamlit voice app.

## Removed
- Login, sign-up, password reset, and user profiles
- MongoDB and user/payment collections
- Paystack checkout, verification, and webhooks
- Word credits, balances, expiry rules, and usage deductions
- Flask webhook server and account/session management

## Kept
- Text-to-speech generation
- Voice selection
- Audio playback
- MP3 download

## Run locally

1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Install/update dependencies:

   `python -m pip install --upgrade -r requirements.txt`

   If you already installed an older version, this updates `edge-tts` to 7.3.0 or newer.
4. Start the app:

   `streamlit run app.py`

5. Open the local address Streamlit displays (normally http://localhost:8501).

**Note:** The app runs locally, but Edge TTS uses Microsoft's online text-to-speech
service, so an internet connection is required. Generated MP3 files are saved
in `generated_audio/` beside `app.py`.

## Fix for the 403 WebSocket error

The reported `speech.platform.bing.com` 403 is consistent with an older Edge TTS
client using Microsoft's old synthesis handshake. This version requires
`edge-tts>=7.3.0`, which includes the upstream fix. If the error persists after
upgrading, close any running Streamlit process, activate the same Python
environment used to run Streamlit, run:

`python -m pip install --upgrade edge-tts`

Then verify:

`python -m pip show edge-tts`

The version should be 7.3.0 or newer.
