# Dataset Labeling Notes

## 1. Dataset Overview
The Task 1 dataset contains 100 manually authored farmer queries. It includes four language categories:

- Roman Hindi: 25 queries
- Hindi (Devanagari): 25 queries
- English: 25 queries
- Mixed language: 25 queries

## 2. Label Format
Each query is labeled with three fields:

- `crop`: The crop mentioned in the query, such as wheat, rice, maize, or tomato. If no crop is identified, the value is `null`.
- `query_category`: The main agricultural topic, such as crop disease, pest management, irrigation, fertilizer, or government scheme. If no category is identified, the value is `unknown`.
- `specific_entity`: The specific issue or entity mentioned, such as yellow leaves, insects, water, or urea. If no specific entity is identified, the value is `null`.

## 3. Labeling Rules
1. Crop names written in English, Hindi, or Roman Hindi are mapped to a standard English crop name.
2. Common spelling variations and transliterations are considered.
3. The main intent of the query determines its category.
4. Specific entities are recorded only when explicitly mentioned.
5. Queries without sufficient information are labeled with `null` or `unknown`, as appropriate.

## 4. Data Preparation
The dataset was manually authored and reviewed for this prototype. It is not an official KCC dataset and is not claimed to represent all real-world farmer queries.

## 5. Limitations
The dataset is small and manually created. Its evaluation results should not be interpreted as proof of performance on unseen real-world farmer queries. Larger datasets collected from reliable sources and independently labeled examples are needed for stronger evaluation.