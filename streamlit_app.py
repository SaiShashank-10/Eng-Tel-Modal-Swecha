import streamlit as st
from transformers import MBartForConditionalGeneration, MBart50TokenizerFast
import os

# Set the Hugging Face token to avoid rate limiting issues
# It's recommended to set this as a secret in your Space settings
HF_TOKEN = os.environ.get("HF_TOKEN", None) 

# Correct path to your model files within the repository
MODEL_REPO = "SaiShashankv10/mbart-en-te-finetuned"
MODEL_SUBFOLDER = "mbart-en-te-model" # The folder you created

st.set_page_config(page_title="English to Telugu Translator", layout="wide")
st.title("Telugu-English Translator")

@st.cache_resource
def load_model():
    """Loads and caches the model and tokenizer."""
    try:
        model = MBartForConditionalGeneration.from_pretrained(
            MODEL_REPO, 
            subfolder=MODEL_SUBFOLDER, 
            token=HF_TOKEN
        )
        tokenizer = MBart50TokenizerFast.from_pretrained(
            MODEL_REPO, 
            src_lang="en_XX", 
            tgt_lang="te_IN", 
            subfolder=MODEL_SUBFOLDER, 
            token=HF_TOKEN
        )
        return model, tokenizer
    except Exception as e:
        st.error(f"Error loading the model: {e}")
        st.stop()

model, tokenizer = load_model()

# --- Translation Function ---
def translate_text(text_to_translate, src_lang="en_XX", tgt_lang="te_IN"):
    """Translates text from source language to target language."""
    if not text_to_translate.strip():
        return ""
    
    tokenizer.src_lang = src_lang
    encoded_text = tokenizer(text_to_translate, return_tensors="pt")
    
    generated_tokens = model.generate(
        **encoded_text,
        forced_bos_token_id=tokenizer.lang_code_to_id[tgt_lang],
        max_length=128
    )
    
    translated_text = tokenizer.batch_decode(generated_tokens, skip_special_tokens=True)[0]
    return translated_text

# --- User Interface ---
col1, col2 = st.columns(2)

with col1:
    st.subheader("English Input:")
    english_text = st.text_area("Enter English text here", height=200, key="eng_input")
    if st.button("Translate to Telugu", use_container_width=True):
        if english_text:
            with st.spinner("Translating..."):
                st.session_state.telugu_output = translate_text(english_text)
        else:
            st.warning("Please enter some English text to translate.")

with col2:
    st.subheader("Telugu Output:")
    telugu_output_text = st.text_area(" ", value=st.session_state.get('telugu_output', ''), height=200, key="tel_output", disabled=True)
