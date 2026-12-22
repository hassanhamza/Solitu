# Setting up Solitu on a new machine

Everything needed to go from a fresh clone to a running project. The steps are
written for macOS and Linux.

## 1. Install the prerequisites

| Tool | Why | Install |
|---|---|---|
| **Git** | Clone the repo | macOS: `xcode-select --install` · Linux: `sudo apt install git` |
| **Python 3.11 – 3.14** | Solitu runs on these versions only | macOS: `brew install python@3.14` · Linux: `sudo apt install python3` |
| **uv** | Installs dependencies and runs everything | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| **Tesseract OCR** | Only for the image redactor | macOS: `brew install tesseract` · Linux: `sudo apt install tesseract-ocr` |

After installing uv, open a new terminal (or run `export PATH="$HOME/.local/bin:$PATH"`)
and check it works:

```bash
uv --version
```

> Install uv with the script above, not with `brew install uv`. On some Macs
> Homebrew builds uv from source, which can take hours.

**Disk space:** the repo itself is about 160 MB. Each package you set up creates
its own environment of 75–900 MB, and the language model adds about 550 MB per
environment. Setting up everything takes about 4–5 GB.

## 2. Clone the repo

```bash
git clone git@github.com:hassanhamza/Solitu.git
cd Solitu
```

If you clone over SSH, your SSH key must be added to your GitHub account. If you
use HTTPS, GitHub asks for a personal access token, not your password.

## 3. Set up the packages you need

Solitu is several Python packages, each in its own folder with its own
environment. Set up only the ones you plan to use.

| Folder | What it is | Needs the language model |
|---|---|---|
| `solitu-analyzer/` | Finds PII in text | Yes |
| `solitu-anonymizer/` | Replaces, masks or encrypts PII | No |
| `solitu-cli/` | Scans files from the terminal | Yes |
| `solitu-structured/` | PII in tables and JSON | Yes |
| `solitu-image-redactor/` | PII in images and DICOM scans | Yes, plus Tesseract |
| `solitu/` | Installs the analyzer and anonymizer together | Yes |

The CLI, structured, image-redactor and `solitu` packages use the analyzer and
anonymizer straight from this repo, so changes you make there are picked up
everywhere.

### Analyzer

```bash
cd solitu-analyzer
uv sync --locked --extra server --extra langextract --group dev
uv run python -m spacy download en_core_web_lg
```

On Apple Silicon Macs and Linux you can install every optional model backend
instead with `uv sync --locked --all-extras --group dev`. On Intel Macs the
`transformers` and `gliner` extras have no compatible builds, so use the command
above.

### Anonymizer

```bash
cd solitu-anonymizer
uv sync --locked --all-extras --group dev
```

### CLI, structured and image redactor

Run these in each folder you need:

```bash
uv sync --locked --all-extras --group dev
uv run python -m spacy download en_core_web_lg
```

### `solitu` (both engines in one environment)

```bash
cd solitu
uv sync --locked
uv run python -m spacy download en_core_web_lg
```

> **`uv sync` removes the language model.** The model is not listed in the
> lockfile, so running `uv sync` again uninstalls it. Re-run the
> `spacy download` command afterwards. `uv run` does not have this problem.

## 4. Run it

### REST API

Start the analyzer:

```bash
cd solitu-analyzer
PORT=5002 uv run python app.py
```

In a second terminal:

```bash
curl localhost:5002/health
curl -X POST localhost:5002/analyze -H "Content-Type: application/json" \
  -d '{"text": "My name is John Smith, call 212-555-1234", "language": "en"}'
```

Start the anonymizer:

```bash
cd solitu-anonymizer
PORT=5001 uv run python app.py
```

```bash
curl -X POST localhost:5001/anonymize -H "Content-Type: application/json" \
  -d '{"text": "My name is John Smith", "analyzer_results": [{"entity_type": "PERSON", "start": 11, "end": 21, "score": 0.85}]}'
```

The image redactor runs the same way from `solitu-image-redactor/`
(`PORT=5003 uv run python app.py`). Stop any server with **Ctrl+C**.

### CLI

```bash
cd solitu-cli
uv run solitu path/to/file.txt     # or a folder: uv run solitu .
```

### Python

Save as `demo.py` inside the `solitu/` folder:

```python
from solitu_analyzer import AnalyzerEngine
from solitu_anonymizer import AnonymizerEngine

text = "My name is John Smith and my phone is 212-555-1234"
results = AnalyzerEngine().analyze(text=text, language="en")
print(AnonymizerEngine().anonymize(text=text, analyzer_results=results).text)
```

```bash
uv run python demo.py
# My name is <PERSON> and my phone is <PHONE_NUMBER>
```

### Web app (Streamlit demo)

A browser page where you paste text and see the PII highlighted and anonymized.
It needs its own environment, created once:

```bash
cd docs/samples/python/streamlit
uv venv --python 3.14 .venv
uv pip install --python .venv -e ../../../../solitu-analyzer -e ../../../../solitu-anonymizer \
  streamlit streamlit-tags st-annotated-text pandas python-dotenv openai
.venv/bin/python -m spacy download en_core_web_lg
```

Then start it:

```bash
.venv/bin/streamlit run solitu_streamlit.py
```

Open http://localhost:8501. The app starts on the spaCy model, which works on
every machine. The Flair and HuggingFace models need PyTorch
(`uv pip install --python .venv torch transformers flair`, not available on
Intel Macs), Azure AI Language needs an Azure key, and the fake-data option
needs an OpenAI key in a `.env` file.

## 5. Run the tests

From any package folder:

```bash
uv run pytest -q
uv run ruff check .
```

On machines without the `transformers` extra, two chunker tests in
`solitu-analyzer` fail because they need it. Everything else should pass.

## Troubleshooting

| Problem | Fix |
|---|---|
| `uv: command not found` | Run `export PATH="$HOME/.local/bin:$PATH"` or open a new terminal |
| `Can't find model 'en_core_web_lg'` | Run `uv run python -m spacy download en_core_web_lg` in that package folder |
| `No module named 'flask'` | The `server` extra is missing: `uv sync --locked --extra server --group dev` |
| `onnxruntime` or `torch` has no wheels for your platform | You are on an Intel Mac; leave out the `gliner` and `transformers` extras |
| `no such file or directory: .venv/bin/streamlit` | You are in the wrong folder; `cd docs/samples/python/streamlit` first |
| Port already in use | Pick another one: `PORT=5010 uv run python app.py`, or `--server.port 8600` for Streamlit |
| `TesseractNotFoundError` | Install Tesseract (see step 1) |
