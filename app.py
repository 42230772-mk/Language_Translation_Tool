import streamlit as st
from deep_translator import GoogleTranslator


LANGUAGES = {
    "Auto Detect": "auto",
    "English": "en",
    "Arabic": "ar",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Italian": "it",
    "Turkish": "tr",
    "Russian": "ru",
    "Chinese": "zh-CN",
    "Japanese": "ja",
    "Korean": "ko",
    "Hindi": "hi"
}


def translate_text(text: str, source_language: str, target_language: str) -> str:
    """Translate text using GoogleTranslator from deep-translator."""
    translator = GoogleTranslator(
        source=source_language,
        target=target_language
    )
    return translator.translate(text)


st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 Language Translation Tool")
st.caption("AI Portfolio Project — Language Translation Tool")

with st.sidebar:
    st.header("Project Details")
    st.write("**Task:** Language Translation Tool")
    st.write("**Developer:** Mohamad Khalife")
    st.write("**Technology:** Python + Streamlit + GoogleTranslator")
    st.write("**Feature:** Source and target language selection")

source_name = st.selectbox(
    "Select source language",
    list(LANGUAGES.keys()),
    index=0
)

target_options = [language for language in LANGUAGES.keys() if language != "Auto Detect"]

target_name = st.selectbox(
    "Select target language",
    target_options,
    index=target_options.index("Arabic")
)

input_text = st.text_area(
    "Enter text to translate",
    height=180,
    placeholder="Type or paste your text here..."
)

translate_button = st.button("Translate", type="primary")

if translate_button:
    if not input_text.strip():
        st.warning("Please enter text before translating.")
    elif LANGUAGES[source_name] == LANGUAGES[target_name]:
        st.warning("Source and target languages must be different.")
    else:
        try:
            with st.spinner("Translating..."):
                translated_text = translate_text(
                    text=input_text,
                    source_language=LANGUAGES[source_name],
                    target_language=LANGUAGES[target_name]
                )

            st.subheader("Translated Text")
            st.success(translated_text)

            st.text_area(
                "Copy-friendly output",
                value=translated_text,
                height=140
            )

        except Exception as error:
            st.error("Translation failed. Please check your internet connection or try different text.")
            st.caption(f"Error details: {error}")

st.divider()

st.subheader("Example Use Cases")
st.write("- Translate internship project descriptions")
st.write("- Translate messages between English, Arabic, French, and other languages")
st.write("- Quickly test multilingual text inputs")