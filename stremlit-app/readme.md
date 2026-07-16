# Duplicate Question Pair Detection using Machine Learning

## Overview

This project detects whether two questions are semantically duplicate or not using Machine Learning and Natural Language Processing (NLP). It takes two user-input questions, extracts multiple handcrafted features along with text vectorization, and predicts whether both questions convey the same meaning.

The application is deployed using **Streamlit** for an interactive web interface.

---

## Features

* Duplicate Question Pair Prediction
* Text Preprocessing
* Feature Engineering
* CountVectorizer-based Text Representation
* Random Forest Classifier
* Interactive Streamlit Web Application
* Trained model stored using Pickle

---

## Dataset

* Quora Question Pairs Dataset
* Contains thousands of pairs of questions labeled as duplicate or non-duplicate.

---

## Machine Learning Pipeline

1. Data Cleaning
2. Text Preprocessing
3. Feature Engineering
4. CountVectorizer
5. Feature Concatenation
6. Random Forest Classification
7. Model Serialization using Pickle

---

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* NLTK
* BeautifulSoup
* Streamlit
* Pickle

---

## Project Structure

```text
Duplicate_question_pairs/
│── app.py
│── helper.py
│── model.pkl
│── cv.pkl
│── requirements.txt
│── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/krashal02/Duplicate_question_pairs.git
```

Move to the project folder:

```bash
cd Duplicate_question_pairs
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app.py
```

---

## Model

* Algorithm: Random Forest Classifier
* Text Vectorization: CountVectorizer
* Model File: `model.pkl`
* Vectorizer File: `cv.pkl`

---

## Future Improvements

* BERT-based Duplicate Question Detection
* Sentence Transformers Embeddings
* FAISS Semantic Search
* Better UI/UX
* Cloud Deployment using Hugging Face or AWS

---

## Author

**Krashal Yaduvanshi**

LinkedIn: *(Add your LinkedIn profile)*

GitHub: https://github.com/krashal02
