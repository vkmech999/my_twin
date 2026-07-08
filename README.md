# My Twin 🧑‍💻🤖

An AI "digital twin" — a chatbot that answers questions **as you**. It runs a
[Gradio](https://www.gradio.app/) chat UI powered by an OpenAI model, and can
use tools to respond to visitors on your behalf.

## Features

- 💬 Web chat interface (Gradio)
- 🧠 Answers in your persona via a customizable system prompt
- 🛠️ Tool calling for actions beyond plain chat

## Requirements

- Python **3.12+**
- [`uv`](https://docs.astral.sh/uv/) (package manager)
- An **OpenAI API key**

## Setup

1. **Install dependencies** (creates the virtual environment automatically):

   ```bash
   uv sync
   ```

2. **Add your API key.** Create a `.env` file in the project root:

   ```env
   OPENAI_API_KEY=sk-your-key-here
   ```

## Run

```bash
uv run main.py
```

Then open the local URL shown in the terminal (usually http://127.0.0.1:7860)
and start chatting.

## Project structure

| File             | Purpose                                           |
| ---------------- | ------------------------------------------------- |
| `main.py`        | App entry point + Gradio chat interface           |
| `context.py`     | The system prompt that defines the twin's persona |
| `tools.py`       | Tool definitions and the tool-call handler        |
| `pyproject.toml` | Project metadata and dependencies                 |

## Customize your twin

- Edit **`context.py`** to change the persona, background, and tone.
- Edit the `EXAMPLES` list in **`main.py`** to change the suggested prompts.
- Add new capabilities in **`tools.py`**.

## Managing dependencies

```bash
uv add <package>      # add a dependency
uv remove <package>   # remove a dependency
uv sync               # install everything from the lockfile
```
