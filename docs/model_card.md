# Model Card – Agriculture SLM Farmer Advisory Assistant

## 1. Model Overview

**Name:** Agriculture SLM – Farmer Advisory Assistant  
**Version:** 0.1 – Rule-Based Baseline  
**Task:** Farmer query parsing and reference-based answer selection  
**Programming Language:** Python  
**Model Type:** Rule-based NLP prototype  
**Development Status:** Initial prototype

This project explores a multilingual agricultural assistance system for farmer queries. The current version uses manually defined keywords, aliases, and regular expressions. It is not a trained Small Language Model.

## 2. Intended Use

The prototype is intended for:

- Exploring agricultural query parsing.
- Identifying crop names and query categories.
- Testing reference-based answer selection.
- Demonstrating abstention when supplied information appears insufficient or unrelated.

It is not approved for autonomous agricultural decision-making.

## 3. Supported Languages

| Language | Current support |
|---|---|
| English | Basic keyword matching |
| Hindi | Basic keyword matching |
| Roman Hindi | Selected spelling aliases |
| Mixed English-Hindi | Selected keyword matching |
| Gujarati | Not implemented or validated |
| Marathi | Not implemented or validated |

## 4. Input and Output

**Task 1 input:** Farmer's agricultural question.

**Task 1 output:**
- Crop
- Query category
- Specific entity

**Task 2 input:**
- Farmer question
- Supplied reference information

**Task 2 output:**
- Answer
- Abstention status
- Human-help recommendation

## 5. Evaluation

The current prototype was evaluated using manually authored datasets.

**Task 1:**
- 100 main queries: 100% reported exact-match accuracy.
- 20 additional queries: 100% reported exact-match accuracy.

**Task 2:**
- 20 question-reference pairs.
- 100% abstention decision accuracy.
- 100% 80-word limit compliance.

These scores are specific to the manually authored test examples. They do not establish generalization or real-world accuracy.

## 6. Limitations

- No trained SLM or neural language model is currently integrated.
- No model training or adapter fine-tuning has been completed.
- Keyword matching may miss semantically related expressions.
- The answer generator returns reference text rather than generating a new contextual answer.
- Gujarati and Marathi support is not validated.
- No CPU inference benchmark or offline model deployment has been completed.
- The system does not independently verify agricultural facts.

## 7. Safety Considerations

The prototype should not be used as the sole source for decisions involving pesticides, chemical dosage, crop treatment, or other safety-critical agricultural recommendations.

When information is insufficient or appears unrelated, the system should abstain. Farmers should consult qualified agricultural experts, their nearest Krishi Vigyan Kendra (KVK), or the Kisan Call Centre.

## 8. Ethical and Data Considerations

Current evaluation examples were manually authored. No claim is made that they represent actual farmer conversations or official KCC records.

Future datasets should be collected with appropriate permissions, reviewed by agricultural experts, and checked for language and regional representation.

## 9. Future Improvements

- Integrate and evaluate a small language model.
- Improve multilingual and Roman-script support.
- Use independently collected and expert-reviewed datasets.
- Evaluate factual grounding and answer quality.
- Measure model size, CPU inference speed, and memory usage.
- Explore quantization and offline deployment.

**Current status:** Rule-based baseline prototype; not a trained or deployed SLM.


## Pretrained SLM Experiment

**Model name:** Qwen2.5-0.5B-Instruct  
**Model source:** Hugging Face — Qwen/Qwen2.5-0.5B-Instruct  
**Model type:** Pretrained instruction-tuned language model  
**Testing environment:** Google Colab CPU  
**Fine-tuning:** Not performed

### Tested Capabilities
- English reference-based question answering.
- Hindi reference-based question answering.
- Roman Hindi reference-based question answering.
- Short answers using supplied reference information.

### Preliminary Benchmark
- Generated tokens: 27
- Generation time: 7.49 seconds
- CPU inference speed: 3.61 tokens/second

### Known Limitations
- Prompt wording affects output quality.
- Roman Hindi may contain spelling or transliteration errors.
- Only a few manually prepared examples were tested.
- Large-scale factual accuracy and groundedness are not established.
- The model has not been fine-tuned for agricultural advisory.
- Human verification is necessary before using agricultural recommendations.

### Intended Use
This experiment is a prototype for studying small language models in low-resource agricultural question-answering scenarios. It is not a validated agricultural advisory system.