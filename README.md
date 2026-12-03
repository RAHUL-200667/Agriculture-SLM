# Agriculture-SLM – Smart Farmer Advisory Assistant

A multilingual agricultural question-answering prototype designed to help farmers submit queries in English, Hindi, Roman Hindi, and mixed-language formats.

The project demonstrates farmer query parsing, agricultural category detection, and reference-based answer generation with an abstention mechanism.

**Project Status:** Working Prototype – Rule-Based Baseline with React Frontend and FastAPI Backend.

## 1. Project Objectives

- Identify the crop mentioned in a farmer's query.
- Classify the query into an agricultural category.
- Extract a specific entity or issue.
- Generate answers using supplied reference information.
- Abstain when the reference is empty, too short, or appears unrelated.
- Limit answers to a maximum of 80 words.
- Provide a simple multilingual chat interface.

## 2. Current Implementation

### Task 1: Farmer Query Parser

The parser uses Python keyword matching and aliases to extract:

- `crop`
- `query_category`
- `specific_entity`

Supported crop examples:

- Wheat
- Rice
- Maize
- Cotton
- Tomato
- Potato
- Mustard

Supported query categories:

- Crop disease
- Pest management
- Irrigation
- Fertilizer
- Government schemes

### Task 2: Reference-Based Answer Generation

The answer generator:

- Checks crop compatibility between the question and reference.
- Checks keyword overlap.
- Uses the supplied reference to produce an answer.
- Abstains when the reference is empty, too short, or appears unrelated.
- Limits the answer to 80 words.
- Provides KVK or Kisan Call Centre guidance.

The current answer generator is a rule-based baseline, not an LLM-powered answer generator.

## 3. Technology Stack

**Frontend**
- React.js
- Vite
- Tailwind CSS
- Lucide React

**Backend**
- Python
- FastAPI
- Uvicorn
- Regular Expressions
- JSON

**Model Experiment**
- Qwen2.5-0.5B-Instruct
- Hugging Face Transformers
- PyTorch
- Google Colab CPU inference experiment

The Qwen model was downloaded and tested for preliminary inference only. It has not been fine-tuned or integrated into the application.

## 4. Project Structure

```text
Agriculture-SLM/
│
├── dataset/
│   ├── test_queries.json
│   ├── independent_test_queries.json
│   └── task2_test_cases.json
│
├── docs/
│   ├── labeling_notes.md
│   ├── model_card.md
│   └── technical_report.md
│
├── evaluation/
│
├── models/
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   └── index.css
│   ├── package.json
│   └── vite.config.js
│
├── src/
│   ├── api.py
│   ├── main.py
│   ├── parser.py
│   ├── answer_generator.py
│   ├── evaluate_parser.py
│   ├── evaluate_dataset.py
│   ├── evaluate_independent.py
│   └── evaluate_answer.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## 5. Installation and Execution

### Prerequisites

- Python 3
- Node.js and npm
- Git
- VS Code (recommended)

### Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Agriculture-SLM
```

### Install Python dependencies

```bash
python -m pip install -r requirements.txt
```

### Start the Backend

Run this command from the project root directory:

```bash
python -m uvicorn src.api:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### Start the Frontend

Open a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the Vite development URL shown in the terminal, normally:

```text
http://localhost:5173
```

### API Endpoint

**POST** `/api/ask`

Example request:

```json
{
  "question": "When should I irrigate wheat?",
  "reference": "Wheat should receive its first irrigation at the Crown Root Initiation (CRI) stage."
}
```

The API returns parsed crop information and the reference-based answer.

### Run the Command-Line Demo

From the project root:

```bash
python -m src.main
```

### Evaluate Task 1

```bash
python -m src.evaluate_dataset
python -m src.evaluate_independent
```

### Evaluate Task 2

```bash
python -m src.evaluate_answer
```

## 6. Evaluation Results

### Task 1 – Farmer Query Parsing

| Evaluation Dataset | Test Queries | Reported Exact-Match Accuracy |
|---|---:|---:|
| Main manually authored dataset | 100 | 100% |
| Additional manually authored dataset | 20 | 100% |

The main dataset contains English, Hindi, Roman Hindi, and mixed-language examples.

These results apply only to the manually authored test cases. They do not establish generalization to real-world farmer queries.

### Task 2 – Answer Generation

- Test cases: 20 manually authored examples.
- Expected answers: 9.
- Expected abstentions: 11.
- Correct abstention decisions: 20/20.
- False answers in the test set: 0.
- Missed answers in the test set: 0.
- 80-word limit compliance: 100%.

These results evaluate answer/abstention decisions and response length. They do not establish factual correctness or comprehensive semantic groundedness.

## 7. Safety Considerations

- The system relies on supplied reference information.
- It abstains when the source appears insufficient or unrelated.
- It is not a validated agricultural advisory system.
- It does not independently verify pesticide dosage, chemical safety, or pre-harvest intervals.
- Farmers should consult their nearest Krishi Vigyan Kendra (KVK) or Kisan Call Centre for reliable agricultural guidance.

## 8. Model Experiment

A preliminary experiment was conducted with `Qwen/Qwen2.5-0.5B-Instruct` using Hugging Face Transformers in Google Colab.

- Model: Qwen2.5-0.5B-Instruct.
- Environment: Google Colab CPU.
- Experiment type: Pretrained model inference.
- Fine-tuning: Not performed.
- Adapter training: Not performed.
- Application integration: Not performed.

The experiment showed preliminary responses to selected English, Hindi, and Roman Hindi examples. Results were prompt-sensitive and limited in scope.

## 9. Dataset Information

The current datasets are manually authored for prototype development and evaluation.

They are not official Kisan Call Centre (KCC) datasets or independently validated agricultural benchmarks.

Labeling notes and evaluation details are provided in the `docs/` directory.

## 10. Limitations and Future Improvements

Current limitations:

- Rule-based keyword matching rather than semantic language understanding.
- Limited manually authored evaluation datasets.
- No trained or fine-tuned SLM integrated into the application.
- Reference information is manually supplied through the demo interface.
- No real-world agricultural validation.
- Offline deployment has not been implemented or verified.

Future improvements:

- Integrate a suitable small language model.
- Improve Hindi, Gujarati, and Marathi support.
- Expand testing with independently collected and validated farmer queries.
- Improve semantic relevance and answer-grounding evaluation.
- Evaluate CPU inference speed and memory requirements.
- Build a trusted agricultural knowledge base.
- Evaluate low-connectivity and offline deployment.

## 11. Project Status

**Current status: Working full-stack prototype.**

The React frontend, FastAPI backend, rule-based farmer query parser, reference-based answer generator, and initial evaluation scripts are implemented.

SLM training, fine-tuning, application integration of the Qwen model, offline deployment, and real-world validation remain future work.

This project is an educational prototype and should not be used as a substitute for expert agricultural advice.
