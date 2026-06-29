# 🤖 AI Text Analyzer

AI Text Analyzer is a REST API built with **FastAPI** and **Hugging Face Transformers** that provides multiple Natural Language Processing (NLP) capabilities through a single API.

## ✨ Features

* 📝 Text Summarization
* 😊 Sentiment Analysis
* 🔄 Translation
* 🏸 Entity Recognition
* 🏷️ Text Classification
* 🚀 FastAPI REST API
* 🐳 Docker Support
* 📖 Interactive API Documentation (Swagger)

---

## 🛠️ Tech Stack

* Python 3.12+
* FastAPI
* Transformers (Hugging Face)
* PyTorch
* Uvicorn
* Docker

---

## 📂 Project Structure

```text
app/
│── models/
│── services/
│── entity.py
│── main.py

Dockerfile
requirements.txt
README.md
```

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/your-username/AI-Text-Analyzer.git
cd AI-Text-Analyzer
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate it

Windows

```bash
.venv\Scripts\activate
```

Linux / macOS

```bash
source .venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
uvicorn app.main:app --reload
```

---

## 🐳 Run with Docker

Build the image

```bash
docker build -t ai-text-analyzer .
```

Run the container

```bash
docker run -p 8000:8000 \
-v huggingface-cache:/root/.cache/huggingface \
ai-text-analyzer
```

---

## 📚 API Documentation

After starting the server:

Swagger UI

```
http://localhost:8000/docs
```

ReDoc

```
http://localhost:8000/redoc
```

---

## 📌 Example Endpoints

| Method | Endpoint                       | Description       |
| ------ | ------------------------------ | ----------------- |
| POST   | /summarize                     | Summarize text    |
| POST   | /sentiment-analysis            | Analyze sentiment |
| POST   | /named-entity-recognition      | Named Entity Recognition  |
| POST   | /machine-translation           | Translate text    |
| POST   | /question-answering            | Question Answering  |

---

## ⚡ Performance

* Hugging Face Transformers
* Model caching
* Docker ready


---

## 📄 License

This project is licensed under the MIT License.
