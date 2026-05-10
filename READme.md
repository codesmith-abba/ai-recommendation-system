# AI Recommendation System

A simple collaborative filtering recommendation system built with Python and machine learning concepts.

This project demonstrates how recommendation engines work using:
- User-Based Collaborative Filtering
- Item-Based Collaborative Filtering
- Cosine Similarity

---

## Features

- User-item interaction matrix
- User similarity calculation
- Item similarity calculation
- Collaborative filtering recommendations
- Cosine similarity scoring
- Threshold-based filtering
- Modular recommendation engine
- Interactive recommendation app

---

## Tech Stack

- Python
- pandas
- scikit-learn

Using:
- TF-style recommendation logic
- Cosine similarity
- Collaborative filtering fundamentals

---

## Project Structure

```text
ai-recommendation-system/
│
├── data/
│
├── recommender/
│   ├── __init__.py
│   ├── engine.py
│   └── utils.py
│
├── train.py
├── app.py
├── requirements.txt
└── README.md
```

---

## Recommendation Types

### 1. User-Based Collaborative Filtering

Recommends items based on users with similar behavior.

Example:

```text
Users similar to User A liked Movie4
→ Recommend Movie4 to User A
```

---

### 2. Item-Based Collaborative Filtering

Recommends items similar to items a user already likes.

Example:

```text
Users who liked Movie1 also liked Movie3
→ Recommend Movie3
```

---

## Core Concepts

### User-Item Matrix

The system converts interaction data into a matrix format:

| User | Movie1 | Movie2 | Movie3 |
|------|--------|--------|--------|
| A | 5 | 3 | 4 |
| B | 4 | 0 | 5 |

---

### Cosine Similarity

Similarity between users/items is calculated using cosine similarity:

:contentReference[oaicite:0]{index=0}

Higher similarity means:
- users have similar tastes
- or items receive similar ratings

---

## Installation

Clone the repository:

```bash
git clone https://github.com/codesmith-abba/ai-recommendation-system.git
cd ai-recommendation-system
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run Training Script

```bash
python train.py
```

---

## Run Interactive Recommendation App

```bash
python app.py
```

Example:

```text
Enter User: A

Recommended Movies:
Movie4
```

---

## Example Workflow

1. Create user-item matrix
2. Compute similarity scores
3. Find similar users/items
4. Score unseen movies
5. Generate recommendations

---

## Future Improvements

- Matrix factorization
- Deep learning recommenders
- Hybrid recommendation systems
- Real datasets
- Recommendation APIs
- Web dashboard
- Personalized ranking systems

---

## Learning Outcomes

This project demonstrates:
- recommendation system fundamentals
- collaborative filtering
- similarity-based ranking
- AI behavior modeling
- recommendation scoring logic

---

## Author

Built by CodeSmith