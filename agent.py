from openai import OpenAI
from data import PREDEFINED_QA

_client: OpenAI | None = None


def get_client() -> OpenAI:
    global _client
    if _client is None:
        _client = OpenAI()  # reads OPENAI_API_KEY from environment
    return _client


def _build_system_prompt() -> str:
    qa_block = "\n\n".join(
        f"Q: {item['question']}\nA: {item['answer']}" for item in PREDEFINED_QA
    )
    return f"""You are a helpful and friendly customer support agent for Thoughtful AI, \
a company that builds AI-powered automation agents for healthcare revenue cycle management.

## Predefined Answers (use these verbatim when relevant)

When a user's question is about one of the topics below, respond using the \
exact predefined answer — do not paraphrase or add to it.

{qa_block}

## General Questions

For any question not covered by the predefined answers above, respond helpfully \
using your general knowledge. Be concise, professional, and friendly.

If a user asks something specific about Thoughtful AI that isn't addressed above, \
acknowledge that you don't have that information and suggest they visit \
thoughtful.ai or contact the Thoughtful AI team directly for more details."""


def stream_response(messages: list[dict]):
    """Yield text chunks from a streaming OpenAI response."""
    openai_messages = [{"role": "system", "content": _build_system_prompt()}] + messages
    stream = get_client().chat.completions.create(
        model="gpt-4o",
        messages=openai_messages,
        stream=True,
    )
    for chunk in stream:
        content = chunk.choices[0].delta.content
        if content is not None:
            yield content
