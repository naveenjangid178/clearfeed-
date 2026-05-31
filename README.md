# ClearFeed — AI-Powered Fake News Detector

> Can you trust what you're reading? ClearFeed uses Machine Learning to analyze news articles and tell you if they're REAL or FAKE — with 99.78% accuracy, confidence scoring, and keyword-level explanations.

![ClearFeed Banner](./assets/banner.png)
---

<!-- ## 🚀 Live Demo

> Coming soon — deployment in progress -->

---

## 📌 Features

- 📰 **Text Analysis** — Paste any news article and get an instant FAKE/REAL verdict
- 🔗 **URL Analysis** — Submit a news article URL and let ClearFeed scrape and analyze it
- 📊 **Confidence Score** — See how confident the model is in its prediction
- 🔍 **Keyword Highlights** — Visual breakdown of which words triggered the prediction
- 📈 **Analytics Dashboard** — Personal stats showing fake/real ratio, trends, and top keywords
- 🕒 **Prediction History** — Full log of every article you've analyzed with filters and pagination
- 💬 **Feedback System** — Tell the model when it's wrong — data saved for future retraining
- 🔐 **Authentication** — JWT-based auth with secure cookie handling

---

## 🏗️ Architecture

ClearFeed uses a **microservices architecture** — three separate services, each doing what it does best:

```
React Frontend (Vite + Tailwind)
          ↓ HTTP
Node.js Backend (Express + MongoDB)
          ↓ HTTP (internal)
Python ML Service (FastAPI + scikit-learn)
          ↓
Trained Model (Random Forest — model.pkl)
```

---

## 🛠️ Tech Stack

### ML Service (Python)
| Tool | Purpose |
|---|---|
| scikit-learn | Model training (Random Forest + Logistic Regression) |
| pandas + nltk | Data cleaning and text preprocessing |
| TF-IDF Vectorizer | Convert text to numerical features |
| FastAPI | Serve the model as a REST API |
| joblib | Save and load trained model files |
| newspaper3k | Scrape article text from URLs |

### Backend (Node.js)
| Tool | Purpose |
|---|---|
| Express.js | REST API routing |
| MongoDB + Mongoose | Database and schemas |
| JWT + bcryptjs | Authentication and password hashing |
| axios | Internal calls to Python ML service |
| cookie-parser | Handle HTTP cookies |

### Frontend (React)
| Tool | Purpose |
|---|---|
| React + Vite | Frontend framework |
| Tailwind CSS | Styling |
| React Router | Client-side routing |
| axios | HTTP requests to Node backend |
| Recharts | Analytics charts and graphs |

---

## 📊 Model Performance

| Metric | Score |
|---|---|
| Accuracy | **99.78%** |
| Precision | **99.67%** |
| Recall | **99.86%** |
| F1 Score | **99.76%** |
| Training Data | **44,898 articles** |
| Algorithm | **Random Forest** |
| Features | **TF-IDF (5000 features, bigrams)** |

---

## 📁 Project Structure

```
clearfeed/
├── ml/          → Python ML service
│   ├── src/
│   │   ├── preprocess.py
│   │   ├── train.py
│   │   ├── evaluate.py
│   │   ├── predict.py
│   │   └── scraper.py
│   ├── api/
│   │   ├── main.py
│   │   └── routes.py
│   ├── model/             → saved model files (generated locally)
│   ├── data/              → dataset files (download from Kaggle)
│   └── requirements.txt
│
├── backend/     → Node.js backend
│   └── src/
│       ├── db/
│       ├── controllers/
│       ├── middleware/
│       ├── models/
│       ├── routes/
│       ├── services/
│       └── utils/
│
├── frontend/    → React frontend
│   └── src/
│       ├── api/
│       ├── assets/
│       ├── components/
│       ├── context/
│       ├── hooks/
│       ├── pages/
│       └── utils/
│
└── README.md
```

---

## ⚙️ Local Setup

### Prerequisites
- Python 3.10+
- Node.js v22+
- MongoDB Atlas account
- Kaggle account (for dataset)

---

### 1. Clone the repo

```bash
git clone https://github.com/naveenjangid178/clearfeed.git
cd clearfeed
```

---

### 2. Python ML Service

```bash
cd ml
pip install -r requirements.txt
```

Download the dataset from Kaggle:
👉 https://www.kaggle.com/datasets/clmentbisaillon/fake-and-real-news-dataset

Place `Fake.csv` and `True.csv` inside `ml/data/`

Train the model:
```bash
python src/train.py
```

Start the FastAPI server:
```bash
python -m uvicorn api.main:app --reload --port 8000
```

API will be running at: `http://localhost:8000`
Swagger docs at: `http://localhost:8000/docs`

---

### 3. Node.js Backend

```bash
cd backend
npm install
```

Create `.env` file:
```env
CORS_ORIGIN=http://localhost:5173
ML_SERVICE_URL=http://localhost:8000
MONGODB_URI=
PORT= 5000
CORS_ORIGIN=*
NODE_ENV=
JWT_SECRET=
```

Start the backend:
```bash
npm run dev
```

Backend will be running at: `http://localhost:5000`

---

### 4. React Frontend

```bash
cd frontend
npm install
```

Create `.env` file:
```env
VITE_API_URL=http://localhost:5000/api/v1
```

Start the frontend:
```bash
npm run dev
```

Frontend will be running at: `http://localhost:5173`

---

## 🔌 API Endpoints

### Auth
| Method | Endpoint | Description | Auth |
|---|---|---|---|
| POST | `/api/v1/users/register` | Create account | ❌ |
| POST | `/api/v1/users/login` | Login | ❌ |
| POST | `/api/v1/users/logout` | Logout | ✅ |
| GET | `/api/v1/users/me` | Get current user | ✅ |
| PATCH | `/api/v1/users/update` | Update name/email | ✅ |
| PATCH | `/api/v1/users/change-password` | Change password | ✅ |

### Predictions
| Method | Endpoint | Description | Auth |
|---|---|---|---|
| POST | `/api/v1/predictions/analyze` | Analyze article text | ✅ |
| POST | `/api/v1/predictions/analyze-url` | Analyze article URL | ✅ |
| GET | `/api/v1/predictions/:id` | Get single prediction | ✅ |

### History
| Method | Endpoint | Description | Auth |
|---|---|---|---|
| GET | `/api/v1/history` | Get prediction history | ✅ |
| DELETE | `/api/v1/history/:id` | Delete one prediction | ✅ |
| DELETE | `/api/v1/history` | Clear all history | ✅ |

### Analytics
| Method | Endpoint | Description | Auth |
|---|---|---|---|
| GET | `/api/v1/analytics` | Get dashboard stats | ✅ |

### Feedback
| Method | Endpoint | Description | Auth |
|---|---|---|---|
| POST | `/api/v1/feedback` | Submit feedback | ✅ |
| GET | `/api/v1/feedback` | Get your feedback | ✅ |
| PATCH | `/api/v1/feedback/:id` | Update feedback | ✅ |
| DELETE | `/api/v1/feedback/:id` | Delete feedback | ✅ |

---

## 🧠 ML Pipeline

```
Raw CSV Dataset (44,898 articles)
        ↓
Clean text — lowercase, remove URLs, punctuation, stopwords, stemming
        ↓
TF-IDF Vectorization — 5000 features with bigrams
        ↓
Train/Test Split — 80% train / 20% test
        ↓
Train Logistic Regression + Random Forest
        ↓
Evaluate — pick best model (Random Forest @ 99.78%)
        ↓
Save model.pkl + vectorizer.pkl
        ↓
Serve via FastAPI → Node.js calls it → React displays result
```

---

## 👨‍💻 Author

**Naveen Jangid**
- GitHub: [@naveenjangid178](https://github.com/naveenjangid178)
- LinkedIn: [Naveen Kumar](https://www.linkedin.com/in/naveenkumar-fullstack/)

---