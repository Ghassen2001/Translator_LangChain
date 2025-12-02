import os
import streamlit as st

from groq import Groq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage

# ---------------------------
# Streamlit basic setup
# ---------------------------
st.set_page_config(page_title="Translator (Groq + LCEL)")
st.title("Translator LangChain Example with Groq")

# ---------------------------
# Groq client from env
# ---------------------------
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    st.error(
        "GROQ_API_KEY environment variable is not set.\n\n"
        "Example (Linux/macOS):\n"
        "  export GROQ_API_KEY='your_real_key_here'\n\n"
        "Then run:  streamlit run app.py"
    )
    st.stop()

groq_client = Groq(api_key=GROQ_API_KEY)

# ---------------------------
# LCEL prompt template
# ---------------------------
translate_template = ChatPromptTemplate.from_template(
    "Translate the following from {from_language} to {to_language}. "
    "Provide only the translated text: {statement}"
)

# ---------------------------
# Groq wrapper (LCEL Runnable)
# ---------------------------
def call_groq(prompt_value):
    """
    prompt_value is usually a ChatPromptValue from ChatPromptTemplate.
    We convert it into Groq-style messages and call the API.
    """
    # Convert LangChain prompt value to messages
    if hasattr(prompt_value, "to_messages"):
        lc_messages = prompt_value.to_messages()
    else:
        # Fallback: treat as a single human message
        lc_messages = [HumanMessage(content=str(prompt_value))]

    groq_messages = []
    for m in lc_messages:
        if isinstance(m, HumanMessage):
            role = "user"
        elif isinstance(m, SystemMessage):
            role = "system"
        elif isinstance(m, AIMessage):
            role = "assistant"
        else:
            role = "user"

        groq_messages.append(
            {
                "role": role,
                "content": m.content,
            }
        )

    completion = groq_client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=groq_messages,
        temperature=0,
        max_completion_tokens=512,
        top_p=1,
    )

    return completion.choices[0].message.content.strip()


groq_runnable = RunnableLambda(call_groq)

# LCEL chain: prompt → groq_runnable
chain = translate_template | groq_runnable

# ---------------------------
# Streamlit UI
# ---------------------------
from_language = st.text_input("from_language", value="English")
to_language = st.text_input("to_language", value="French")
statement = st.text_area(
    "statement",
    value="Langchain is so funny to learn."
)

if st.button("Translate"):
    if not statement.strip():
        st.warning("Please provide some text to translate.")
    else:
        try:
            translation = chain.invoke(
                {
                    "from_language": from_language,
                    "to_language": to_language,
                    "statement": statement,
                }
            )

            st.subheader("Translation")
            st.write(translation)
        except Exception as e:
            st.error(f"Error while calling Groq: {e}")
