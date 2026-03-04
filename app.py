import streamlit as st
import openai
from agent import stream_response

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Thoughtful AI Support",
    page_icon="🤖",
    layout="centered",
)

# ── Header ───────────────────────────────────────────────────────────────────
st.title("🤖 Thoughtful AI Support Agent")
st.caption(
    "Ask me anything about Thoughtful AI's healthcare automation agents — "
    "EVA, CAM, PHIL, and more."
)
st.divider()

# ── Session state ─────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages: list[dict] = []

# ── Render chat history ───────────────────────────────────────────────────────
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ── Handle new user input ─────────────────────────────────────────────────────
if prompt := st.chat_input("How can I help you today?"):
    # Validate non-empty input (extra guard beyond Streamlit's built-in)
    prompt = prompt.strip()
    if not prompt:
        st.warning("Please enter a message before submitting.")
        st.stop()

    # Show user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Stream assistant response
    with st.chat_message("assistant"):
        try:
            reply = st.write_stream(
                stream_response(st.session_state.messages)
            )
        except openai.AuthenticationError:
            reply = (
                "Authentication failed. Please check that your "
                "`OPENAI_API_KEY` secret is set correctly in Replit."
            )
            st.error(reply)
        except openai.RateLimitError:
            reply = "I'm receiving too many requests right now. Please wait a moment and try again."
            st.warning(reply)
        except openai.APIConnectionError:
            reply = "I couldn't reach the AI service. Please check your internet connection and try again."
            st.error(reply)
        except openai.APIStatusError as e:
            reply = f"The AI service returned an error (HTTP {e.status_code}). Please try again."
            st.error(reply)
        except Exception as e:
            reply = "An unexpected error occurred. Please try again."
            st.error(f"{reply}\n\n_Details: {e}_")

    st.session_state.messages.append({"role": "assistant", "content": reply})

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.header("About")
    st.markdown(
        "This agent answers questions about **Thoughtful AI's** healthcare "
        "automation platform.\n\n"
        "**Try asking:**\n"
        "- What does EVA do?\n"
        "- Tell me about CAM\n"
        "- How does PHIL work?\n"
        "- What are the benefits of Thoughtful AI's agents?\n"
        "- Tell me about Thoughtful AI's agents"
    )
    st.divider()
    if st.button("Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
