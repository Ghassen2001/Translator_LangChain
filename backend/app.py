import os

from flask import Flask, request, jsonify
from flask_cors import CORS
from groq import Groq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage

# ---------------------------
# Flask app setup
# ---------------------------
app = Flask(__name__)
CORS(app)

# ---------------------------
# Groq client from env
# ---------------------------
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise RuntimeError(
        "GROQ_API_KEY environment variable is not set.\n"
        "  Windows:       set GROQ_API_KEY=your_real_key_here\n"
        "  Linux/macOS:   export GROQ_API_KEY='your_real_key_here'\n"
        "Then run:  python app.py"
    )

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
    if hasattr(prompt_value, "to_messages"):
        lc_messages = prompt_value.to_messages()
    else:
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

        groq_messages.append({"role": role, "content": m.content})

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
# API Routes
# ---------------------------
@app.route("/api/translate", methods=["POST"])
def translate():
    """Expects JSON: { from_language, to_language, statement }"""
    data = request.get_json(force=True)

    from_language = data.get("from_language", "").strip()
    to_language = data.get("to_language", "").strip()
    statement = data.get("statement", "").strip()

    if not from_language or not to_language or not statement:
        return jsonify({"error": "from_language, to_language, and statement are required."}), 400

    try:
        translation = chain.invoke(
            {
                "from_language": from_language,
                "to_language": to_language,
                "statement": statement,
            }
        )
        return jsonify({"translation": translation})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


# ---------------------------
# Run
# ---------------------------
if __name__ == "__main__":
    app.run(debug=True, port=5000)
