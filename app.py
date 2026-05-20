import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import base64
import os
import tempfile

st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌍",
    layout="wide"
)

# ---------------- CSS DESIGN ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f172a 0%, #1e293b 45%, #312e81 100%);
    color: white;
}

.main-card {
    background: rgba(255, 255, 255, 0.09);
    padding: 35px;
    border-radius: 25px;
    border: 1px solid rgba(255,255,255,0.18);
    box-shadow: 0 20px 60px rgba(0,0,0,0.35);
    backdrop-filter: blur(14px);
}

.title {
    text-align: center;
    font-size: 52px;
    font-weight: 900;
    background: linear-gradient(90deg, #38bdf8, #a78bfa, #facc15);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    font-size: 19px;
    color: #dbeafe;
    margin-bottom: 35px;
}

.feature-box {
    background: rgba(255,255,255,0.10);
    padding: 18px;
    border-radius: 18px;
    border-left: 5px solid #38bdf8;
    color: #e0f2fe;
    font-size: 16px;
}

.result-box {
    background: linear-gradient(135deg, rgba(16,185,129,0.25), rgba(59,130,246,0.22));
    padding: 25px;
    border-radius: 20px;
    border: 1px solid rgba(255,255,255,0.22);
    color: white;
    font-size: 22px;
    line-height: 1.8;
    min-height: 120px;
}

.small-card {
    background: rgba(255,255,255,0.10);
    padding: 15px;
    border-radius: 15px;
    text-align: center;
    border: 1px solid rgba(255,255,255,0.14);
}

.footer {
    text-align: center;
    color: #cbd5e1;
    font-size: 14px;
    margin-top: 35px;
}

div.stButton > button {
    background: linear-gradient(90deg, #2563eb, #7c3aed);
    color: white;
    border: none;
    border-radius: 14px;
    padding: 12px 20px;
    font-weight: 700;
    font-size: 17px;
}

div.stButton > button:hover {
    background: linear-gradient(90deg, #1d4ed8, #6d28d9);
    color: white;
    transform: scale(1.01);
}

textarea {
    border-radius: 18px !important;
}

.stSelectbox label, .stTextArea label {
    color: #f8fafc !important;
    font-weight: 700 !important;
}

h1, h2, h3, p, label {
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

# ---------------- LANGUAGES ----------------
languages = {
    "Auto Detect": "auto",
    "English": "en",
    "Arabic": "ar",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Italian": "it",
    "Turkish": "tr",
    "Portuguese": "pt",
    "Russian": "ru",
    "Chinese": "zh-CN",
    "Japanese": "ja",
    "Korean": "ko",
    "Hindi": "hi",
    "Urdu": "ur",
    "Romanian": "ro",
    "Dutch": "nl",
    "Greek": "el"
}

tts_supported = {
    "English": "en",
    "Arabic": "ar",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Italian": "it",
    "Turkish": "tr",
    "Portuguese": "pt",
    "Russian": "ru",
    "Japanese": "ja",
    "Korean": "ko",
    "Hindi": "hi",
    "Urdu": "ur",
    "Dutch": "nl",
    "Greek": "el"
}

# ---------------- SESSION STATE ----------------
if "translated_text" not in st.session_state:
    st.session_state.translated_text = ""

if "history" not in st.session_state:
    st.session_state.history = []

# ---------------- HEADER ----------------
st.markdown('<div class="title">🌍 Language Translation Tool</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">AI-powered multilingual translator with text download, word counter, and speech output</div>',
    unsafe_allow_html=True
)

st.markdown('<div class="main-card">', unsafe_allow_html=True)

# ---------------- MAIN LAYOUT ----------------
left_col, right_col = st.columns([1.15, 0.85])

with left_col:
    st.subheader("📝 Input Text")

    input_text = st.text_area(
        "Enter the text you want to translate:",
        height=260,
        placeholder="Type or paste your text here..."
    )

    words = len(input_text.split())
    characters = len(input_text)

    stat1, stat2 = st.columns(2)
    with stat1:
        st.markdown(f'<div class="small-card">Words<br><b>{words}</b></div>', unsafe_allow_html=True)
    with stat2:
        st.markdown(f'<div class="small-card">Characters<br><b>{characters}</b></div>', unsafe_allow_html=True)

with right_col:
    st.subheader("⚙️ Translation Settings")

    source_language = st.selectbox(
        "Source Language",
        list(languages.keys()),
        index=0
    )

    target_language = st.selectbox(
        "Target Language",
        list(languages.keys())[1:],
        index=1
    )

    st.markdown("""
    <div class="feature-box">
    Select the original language and the language you want to translate into.
    You can use <b>Auto Detect</b> if you are not sure about the source language.
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    translate_btn = st.button("🚀 Translate Now", use_container_width=True)
    clear_btn = st.button("🧹 Clear Result", use_container_width=True)

# ---------------- BUTTON ACTIONS ----------------
if clear_btn:
    st.session_state.translated_text = ""
    st.session_state.history = []
    st.rerun()

if translate_btn:
    if input_text.strip() == "":
        st.warning("⚠️ Please enter text before translating.")
    elif source_language == target_language:
        st.warning("⚠️ Source and target languages cannot be the same.")
    else:
        try:
            translated = GoogleTranslator(
                source=languages[source_language],
                target=languages[target_language]
            ).translate(input_text)

            st.session_state.translated_text = translated

            st.session_state.history.append({
                "source": source_language,
                "target": target_language,
                "input": input_text,
                "output": translated
            })

            st.success("✅ Translation completed successfully!")

        except Exception as error:
            st.error("❌ Translation failed. Please check your internet connection or try another language.")
            st.write(error)

# ---------------- RESULT ----------------
if st.session_state.translated_text:
    st.markdown("---")
    st.subheader("✅ Translated Text")

    st.markdown(
        f'<div class="result-box">{st.session_state.translated_text}</div>',
        unsafe_allow_html=True
    )

    col_a, col_b = st.columns(2)

    with col_a:
        st.download_button(
            label="⬇️ Download Translation",
            data=st.session_state.translated_text,
            file_name="translated_text.txt",
            mime="text/plain",
            use_container_width=True
        )

    with col_b:
        st.code(st.session_state.translated_text, language=None)

    # Text to speech
    st.subheader("🔊 Listen to Translation")

    if target_language in tts_supported:
        try:
            tts = gTTS(
                text=st.session_state.translated_text,
                lang=tts_supported[target_language]
            )

            temp_audio = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
            tts.save(temp_audio.name)

            with open(temp_audio.name, "rb") as audio_file:
                audio_bytes = audio_file.read()

            st.audio(audio_bytes, format="audio/mp3")

            os.remove(temp_audio.name)

        except Exception:
            st.warning("⚠️ Audio is not available right now. Translation still works correctly.")
    else:
        st.warning("⚠️ Text-to-Speech is not supported for this selected language.")

# ---------------- HISTORY ----------------
if len(st.session_state.history) > 0:
    st.markdown("---")
    st.subheader("🕘 Translation History")

    for i, item in enumerate(reversed(st.session_state.history[-5:]), start=1):
        with st.expander(f"Translation {i}: {item['source']} ➜ {item['target']}"):
            st.write("Original Text:")
            st.info(item["input"])

            st.write("Translated Text:")
            st.success(item["output"])

st.markdown('</div>', unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown(
    '<div class="footer">Developed for CodeAlpha Artificial Intelligence Internship | Language Translation Tool</div>',
    unsafe_allow_html=True
)