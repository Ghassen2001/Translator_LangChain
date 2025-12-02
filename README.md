# Translator App (Groq + LangChain + Streamlit)

This is a simple translation web app built with:

- **Groq API** (called directly via the Python client)
- **LangChain LCEL** for prompt and runnable composition
- **Streamlit** for the UI

The user provides three arguments:

- `from_language`
- `to_language`
- `statement`

The app calls the Groq model and prints only the translated text on screen.

---

## 1. Project Structure

```text
.
├── app.py           # Streamlit app (Groq + LCEL)
├── requirements.txt # Python dependencies
└── README.md        # This file
