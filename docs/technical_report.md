# Technical Report
## Agriculture SLM – Multilingual Farmer Advisory Assistant

**Project:** Agriculture SLM – Farmer Advisory Assistant  
**Implementation language:** Python  
**Project type:** Rule-based prototype  
**Evaluation datasets:** Manually authored test cases

---

## 1. Problem Statement and Objectives

Farmers may ask agricultural questions using English, Hindi, Roman Hindi, or mixed-language expressions. Spelling variations and limited internet connectivity can make digital agricultural assistance challenging.

The objective of this project is to develop a prototype that explores two capabilities:

1. Farmer query parsing: identifying the crop, query category, and specific entity from a farmer's question.
2. Reference-based answer generation: producing a response from supplied agricultural information and abstaining when the source appears insufficient or unrelated.

The intended direction is an offline-capable multilingual farmer advisory assistant. The current implementation is an initial rule-based baseline, not a trained Small Language Model (SLM).

## 2. System Architecture and Implementation

The prototype has two main components.

### Task 1: Farmer Query Parser

The parser uses Python keyword matching and regular expressions to extract:

- `crop`: crop mentioned in the question.
- `query_category`: agricultural query category.
- `specific_entity`: specific issue or entity mentioned.

Supported categories include:

- Crop disease
- Pest management
- Irrigation
- Fertilizer
- Government scheme
- Unknown

Supported crop examples include wheat, rice, maize, cotton, tomato, potato, and mustard.

The parser handles selected English, Hindi, and Roman Hindi spellings through manually defined keyword lists.

### Task 2: Reference-Based Answer Generation

The answer generator uses the farmer's question and a supplied reference snippet.

Its current processing steps are:

1. Check for empty or insufficient reference text.
2. Identify crop names in the question and reference.
3. Reject a mismatch when both crop names are identified and differ.
4. Extract keywords and check for overlap.
5. Abstain if the reference appears unrelated.
6. Return up to the first 80 words of the supplied reference.

The response also provides a recommendation to contact the nearest KVK or Kisan Call Centre for further guidance.

## 3. Dataset and Evaluation Methodology

### Task 1 datasets

Two manually authored datasets were used:

- Main dataset: 100 farmer queries, with 25 examples in each of four groups: English, Hindi, Roman Hindi, and mixed language.
- Additional dataset: 20 manually authored queries, with 5 examples in each of the same four groups.

The labels were manually reviewed and corrected during baseline development. Therefore, the reported scores should be interpreted as results on curated examples, not as unbiased estimates of performance on unseen real-world farmer queries.

### Task 2 dataset

A manually authored dataset containing 20 question-reference pairs was used.

The examples include relevant references, unrelated references, empty references, and multiple language formats.

The evaluation checks whether the system makes the expected answer-versus-abstention decision and whether returned answers remain within 80 words.

## 4. Evaluation Results

### Task 1: Query Parsing

| Metric | Main dataset | Additional dataset |
|---|---:|---:|
| Number of queries | 100 | 20 |
| Crop accuracy | 100% | 100% |
| Category accuracy | 100% | 100% |
| Entity accuracy | 100% | 100% |
| Exact-match accuracy | 100% | 100% |

The main dataset reported 25/25 exact matches in each language group: English, Hindi, Roman Hindi, and mixed language.

The additional dataset reported 5/5 exact matches in each group.

The reported macro-F1 on the main curated dataset was 1.00. These results are limited by the small, manually authored datasets and label review during development.

### Task 2: Reference-Based Answer Generation

| Metric | Result |
|---|---:|
| Total test cases | 20 |
| Correct answer decisions | 9 |
| Correct abstentions | 11 |
| False answers | 0 |
| Missed answers | 0 |
| Abstention decision accuracy | 100% |
| 80-word limit compliance | 100% |

The system passed all 20 manually authored test cases after rule and alias improvements.

These metrics measure decision agreement with the manually assigned expected labels. They do not establish factual correctness, semantic understanding, or real-world agricultural safety.

## 5. Safety and Limitations

The current system has several important limitations:

- It is a rule-based keyword-matching prototype, not a trained SLM.
- Keyword overlap does not guarantee semantic relevance or factual entailment.
- Returning the first 80 words of a reference is not equivalent to generating a concise, question-specific answer.
- Gujarati and Marathi answer generation have not been implemented or validated.
- The datasets are small and manually authored, not official KCC data or independently validated farmer datasets.
- Offline model inference, quantization, model training, and adapter fine-tuning have not been implemented or benchmarked.
- The system does not validate pesticide dosage, chemical safety, or pre-harvest intervals.

For safety, the prototype abstains when it detects empty, insufficient, unrelated, or crop-mismatched information. Farmers are directed to seek further guidance from a KVK or Kisan Call Centre. This rule-based check is not a substitute for expert agricultural review.

## 6. Future Work and Conclusion

The next development stages are:

1. Integrate and evaluate a suitable small language model.
2. Improve multilingual handling for Hindi, Gujarati, and Marathi, including Roman-script queries.
3. Build a larger, independently collected and expert-reviewed test dataset.
4. Evaluate answer groundedness, factual correctness, and language quality.
5. Test on CPU and measure model size, inference speed, and memory usage.
6. Explore quantization and offline deployment.
7. Improve safety checks for agricultural recommendations.

The current project establishes a working Python baseline for farmer query parsing and reference-based answer-versus-abstention decisions. Further model integration, independent evaluation, and agricultural expert validation are required before it can be considered a reliable farmer advisory assistant.

## Preliminary SLM Experiment: Qwen2.5-0.5B-Instruct

**Model:** Qwen/Qwen2.5-0.5B-Instruct  
**Device:** CPU (Google Colab)  
**Fine-tuning:** Not performed. The pretrained model was tested using inference only.

### Preliminary Language Tests

The model was tested with short reference-based questions in English, Hindi (Devanagari), and Roman Hindi. It generated correct answers in selected examples, but results were sensitive to prompt wording. The Roman Hindi output contained a minor transliteration error ("Geha" instead of "Gehu").

These tests are preliminary and do not establish general language accuracy.

### CPU Inference Benchmark

| Metric | Result |
|---|---:|
| Generated tokens | 27 |
| Generation time | 7.49 seconds |
| CPU inference speed | 3.61 tokens/second |

This is a single preliminary measurement on the available Google Colab CPU runtime. Performance may vary with hardware and input length.

### Limitations

- No fine-tuning or adapter training was performed.
- Only a few manual examples were tested with the pretrained model.
- Language quality and factual groundedness have not been evaluated at scale.
- The model's outputs require validation before real agricultural use.