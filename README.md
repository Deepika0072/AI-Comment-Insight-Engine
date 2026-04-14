# 💬 AI Comment Analyzer

An intelligent full-stack AI application that analyzes user comments using NLP and Transformer models.
Supports direct text input as well as YouTube video comment extraction.

---

## 🚀 Features

* 🔍 Analyze single or multiple comments
* 🎥 Extract comments from YouTube videos
* 🤖 Hybrid sentiment analysis:

  * VADER (rule-based NLP)
  * BERT (transformer model)
* 🎯 Final sentiment classification (Positive / Negative / Neutral)
* 🎨 Interactive Streamlit UI with modern design
* 📊 Sentiment visualization (charts)
* 📥 Download results as CSV

---

## 🧠 Tech Stack

### Backend

* FastAPI
* Python
* VADER (NLTK)
* BERT (HuggingFace Transformers)

### Frontend

* Streamlit

### APIs

* YouTube Data API v3

---

## 📁 Project Structure

```
ai-comment-analyzer/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── routes/
│   │   ├── services/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── utils/
│   │   ├── config/
│   │
│   ├── requirements.txt
│   ├── .env
│
├── frontend/
│   ├── app.py
│
├── docker-compose.yml
├── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/ai-comment-analyzer.git
cd ai-comment-analyzer
```

---

### 2️⃣ Backend Setup

```bash
cd backend
python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

---

### 3️⃣ Add Environment Variables

Create `.env` file:

```
YOUTUBE_API_KEY=your_api_key_here
```

---

### 4️⃣ Run Backend

```bash
python -m uvicorn app.main:app --reload
```

---

### 5️⃣ Run Frontend

```bash
cd ../frontend
streamlit run app.py
```

---

## 🌐 Usage

### Option 1:

* Enter comments manually

### Option 2:

* Paste YouTube video URL

Click **Analyze** to see results.

---

## 📊 Output

* Sentiment classification:

  * 🟢 Positive
  * 🔴 Negative
  * ⚪ Neutral
* Interactive charts
* Downloadable CSV report

---

## 💡 Key Highlights

* Combines rule-based and deep learning approaches
* Handles real-world noisy text (slang, Hinglish)
* Clean and responsive UI
* Modular backend architecture

---

## 🚀 Future Improvements

* 🔍 Keyword extraction
* 🌍 Multilingual support
* ☁️ Cloud deployment
* 🔐 User authentication

---

## 👩‍💻 Author

Deepika Yadav

---

## ⭐ If you like this project

Give it a ⭐ on GitHub!
