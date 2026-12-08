# LangSmith-LLM-Workflows

Examples from the LangSmith-LLM-Workflows, covering simple and sequential LLM calls, RAG pipelines, tracing, tool-calling agents, and LangGraph workflows.

## Requirements

- Python 3.13 recommended
- A Groq API key
- Optional: LangSmith credentials for tracing
- Optional: A Weatherstack API key for `4_agent.py`

## Setup

Create a virtual environment and install the dependencies:

```powershell
py -3.13 -m venv myenv
.\myenv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Create a `.env` file in the project root:

```dotenv
GROQ_API_KEY=your_groq_api_key

# Enable optional LangSmith tracing
LANGSMITH_TRACING_V2=true
LANGSMITH_API_KEY=your_langsmith_api_key
LANGSMITH_PROJECT=LangSmith-LLM-Workflows

# Required only for 4_agent.py
WEATHERSTACK_API_KEY=your_weatherstack_api_key
```

Keep `.env` private. It is excluded by `.gitignore`.

## Run the examples

Run an example from the project root:

```powershell
python 1_simple_llm_call.py
python 2_sequential_chain.py
python 3_rag_v1.py
python 3_rag_v2.py
python 3_rag_v3.py
python 3_rag_v4.py
python 4_agent.py
python 5_langgraph.py
```

## Example overview

| File | Description |
| --- | --- |
| `1_simple_llm_call.py` | Single prompt sent through a Groq model |
| `2_sequential_chain.py` | Two-step report generation and summarization chain |
| `3_rag_v1.py` | Interactive RAG pipeline using a PDF and FAISS |
| `3_rag_v2.py` | RAG pipeline with LangSmith tracing |
| `3_rag_v3.py` | Traced RAG pipeline grouped into a single root run |
| `3_rag_v4.py` | Cached and reusable FAISS indexes |
| `4_agent.py` | Tool-calling agent with web search and weather tools |
| `5_langgraph.py` | Parallel LangGraph essay evaluation workflow |

The RAG examples use `islr.pdf` from the project root. `3_rag_v4.py` stores generated indexes in `.indices/`, which is ignored by Git.
