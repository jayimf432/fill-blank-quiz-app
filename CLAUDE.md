# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Fill-in-the-blank quiz app combining Google Gemini API for question generation and BERT for answer validation. The architecture involves two ML models working in tandem: Gemini generates questions with ground-truth answers, while BERT predicts the masked word to simulate a student taking the quiz.

## Development Commands

**Environment setup:**
```bash
conda create -n ml-env python=3.10 -y
conda activate ml-env
pip install -r requirements.txt
```

**Run Streamlit UI:**
```bash
PYTHONPATH=$(pwd) streamlit run src/ui.py
```
App runs at http://localhost:8501

**Run FastAPI backend (optional):**
```bash
uvicorn src.api:app --reload
```
Backend runs at http://127.0.0.1:8000

**Run tests:**
```bash
PYTHONPATH=$(pwd) pytest tests/
```

**Test single file:**
```bash
PYTHONPATH=$(pwd) pytest tests/test_inference.py -v
```

## Architecture

### Two-Model Pipeline
1. **Question Generation** (`src/generator.py`):
   - Uses `gemini-2.5-flash` to generate fill-in-the-blank questions
   - Validates that questions contain exactly one blank (`___`)
   - Can optionally pass BERT `solver` to auto-correct answers via `top_k` predictions
   - Includes validation: `_ensure_one_blank()`, `_single_token()`, `_dedupe_keep_order()`

2. **Answer Validation** (`src/inference.py`):
   - Uses `google-bert/bert-base-uncased` for fill-mask predictions
   - Pipeline wraps Hugging Face transformers with consistent output format
   - Configurable `top_k` parameter (default: 5)

### Request Flow
**Streamlit UI** (`src/ui.py`):
1. User selects difficulty and number of questions
2. `FillMaskModel` is instantiated and passed to `generate_questions()`
3. Generator creates questions with BERT-validated answers
4. UI loops through questions, replacing `___` with `[MASK]` for BERT
5. Compares BERT predictions against Gemini's ground truth
6. Displays score

**FastAPI** (`src/api.py`):
- `/predict`: Direct fill-mask inference endpoint
- `/generate-quiz`: Full quiz generation + scoring
- `/health`: Health check

### Key Integration Points
- **Generator-Solver coupling**: `src/generator.py:103` - `generate_questions()` accepts optional `solver` parameter. When provided, validates Gemini answers against BERT's top-k predictions (`src/generator.py:137-145`)
- **Blank token mapping**: App uses `___` for UI/display, `[MASK]` for BERT model. Conversion happens in `src/ui.py:80` and `src/api.py:33`

## Configuration

**API Key**: Stored in `.streamlit/secrets.toml`:
```toml
GEMINI_API_KEY = "your_key_here"
```
Get key from https://ai.google.dev/

**Model config** (`src/config.py`):
- `MODEL_NAME`: BERT model identifier
- `TOP_K`: Number of predictions to return

## Testing Notes

The test suite (`tests/test_inference.py`) validates BERT predictions. When adding new question validation logic in `generator.py`, ensure it doesn't break the `_ensure_one_blank()` → `[MASK]` conversion that BERT expects.
