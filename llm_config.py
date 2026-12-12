import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

DEFAULT_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


class ModelConfigurationError(Exception):
    """Raised when API keys or model settings are invalid."""


def get_api_key() -> str:
    api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("gemini")
    if not api_key:
        try:
            import streamlit as st
            if "GOOGLE_API_KEY" in st.secrets:
                api_key = st.secrets["GOOGLE_API_KEY"]
            elif "gemini" in st.secrets:
                api_key = st.secrets["gemini"]
        except Exception:
            pass

    if not api_key or not api_key.strip():
        raise ModelConfigurationError(
            "GOOGLE_API_KEY is not configured. Set it in your environment or secrets."
        )
    return api_key.strip()


def load_chat_model(model_name: str = DEFAULT_MODEL, temperature: float = 0.3) -> ChatGoogleGenerativeAI:
    api_key = get_api_key()
    try:
        return ChatGoogleGenerativeAI(
            model=model_name,
            google_api_key=api_key,
            temperature=temperature,
        )
    except Exception as exc:
        raise ModelConfigurationError(f"Failed to initialize chat model: {exc}") from exc
