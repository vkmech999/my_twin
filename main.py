from openai import OpenAI
from context import TWIN_SYSTEM_PROMPT
from tools import tools, handle_tool_calls
from dotenv import load_dotenv
import gradio as gr

EXAMPLES = [
    "Tell me about your background and experience.",
    "What kinds of projects are you working on now?",
    "What are your strongest technical skills?",
    "How can I get in touch with you?",
]

load_dotenv(override=True)

MODEL_NAME = "gpt-5.4-mini"

openai_client = OpenAI()

system = [{"role": "system", "content": TWIN_SYSTEM_PROMPT}]


def chat_with_twin(messages, history):
    messages = system + history + [{"role": "user", "content": messages}]
    response = openai_client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages
    )

    while response.choices[0].finish_reason == "tool_call":
        message = response.choices[0].message
        tool_calls = message.tool_calls
        tool_response = handle_tool_calls(tool_calls)
        messages.append(message)
        messages.extend(tool_response)
        response = openai_client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages, tools=tools
        )
    return response.choices[0].message.content


if __name__ == "__main__":
    gr.ChatInterface(
        chat_with_twin,
        title="Twin AI Chat",
        examples=EXAMPLES,
        description="Chat with my AI twin. Ask questions, get answers, and explore the capabilities of my AI companion.",
        chatbot=gr.Chatbot(show_label=False),
    ).launch()