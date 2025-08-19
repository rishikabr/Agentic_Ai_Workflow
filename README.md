## Agentic LangGraph Examples

This repository contains small, focused examples demonstrating agentic patterns using LangGraph and LangChain. It includes:

- Basic hello-world entry in `main.py`
- A tool-calling agent graph in `debugging/agent.py`
- Several example notebooks under `Agents/`, `Basic chatbot/`, `HumanAssistance/`, and `Multimodal/`

### Prerequisites

- Python 3.11 (see `.python-version`)
- An environment with the libraries listed in `pyproject.toml` or `requirements.txt`
- API keys for Groq and optionally LangSmith

### Quickstart

1. Create and activate a virtual environment (recommended):
   - Windows (PowerShell):
     ```powershell
     python -m venv .venv
     .venv\Scripts\Activate.ps1
     ```
   - macOS/Linux:
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

2. Install dependencies (choose one):
   - Using requirements.txt:
     ```bash
     pip install -r requirements.txt
     ```
   - Using pyproject (with pip):
     ```bash
     pip install .
     ```

3. Set environment variables. Create a `.env` file at the project root or export these variables in your shell:
   ```env
   GROQ_API_KEY=your_groq_api_key
   LANGCHAIN_API_KEY=your_langsmith_api_key  # optional but recommended
   ```

4. Run a quick sanity check:
   ```bash
   python main.py
   ```

### Using the Tool-Calling Agent Graph

The file `debugging/agent.py` constructs a simple LangGraph that allows the model to call a single `add` tool. You can import the compiled graph `tool_agent` from other modules or notebooks and invoke it with a messages state compatible with LangChain.

High level flow:

1. Messages enter the `tool_calling_llm` node.
2. If the model requests a tool call, execution routes to the `tools` node.
3. After tools run, control loops back to `tool_calling_llm` until no tool call is needed, then ends.

### Notebooks

Example notebooks live under these directories:

- `Agents/` — multi-agent coordination patterns. See `Agents/multiagents.ipynb`.
- `Basic chatbot/` — a minimal chat loop. See `Basic chatbot/basic_chatbot.ipynb`.
- `HumanAssistance/` — human-in-the-loop example. See `HumanAssistance/humaninloop.ipynb`.
- `Multimodal/` — basic text+image workflow. See `Multimodal/multimodal-openai.ipynb`.

Open them with Jupyter or VS Code to explore interactive examples.

### Project Metadata

- Name: `agentic-langgraph`
- Python: `>=3.11`
- Key libraries: `langgraph`, `langchain`, `langchain-groq`, `langchain-tavily`, `langsmith`, `python-dotenv`, `ipykernel`

### Contributing

Contributions are welcome. Please open an issue or PR describing your change.

### Putting This Code on GitHub

If this project isn’t already a Git repository:

```bash
git init
git add .
git commit -m "Initial commit: agentic-langgraph examples"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

If it’s already a Git repo (this folder has a `.git/` directory), just push:

```bash
git add .
git commit -m "Tidy comments and README"
git push
```

### License

Add your preferred license (e.g., MIT, Apache-2.0) to a `LICENSE` file.

