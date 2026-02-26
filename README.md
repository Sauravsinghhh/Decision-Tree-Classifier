# 🍎 Fruit Finder AI 🍊

A professional-grade fruit classifier built with **scikit-learn**, **FastAPI**, and **Gradio**. This project demonstrates a clean, modular architecture for deploying machine learning models.

## 🚀 Features

- **Decision Tree Model**: Trained on structural fruit characteristics (texture and color).
- **Modular Design**: Core logic is encapsulated in `model_utils.py` for shared use across components.
- **Micro-API**: A lightweight FastAPI backend for programmatic access.
- **Premium UI**: A glassmorphic, responsive interface built with Gradio Blocks.

## 🛠️ Tech Stack

- **ML Framework**: Scikit-Learn (DecisionTreeClassifier)
- **Backend**: FastAPI & Uvicorn
- **Frontend**: Gradio (Custom CSS)
- **Data Handling**: NumPy

## 📦 Installation

```bash
pip install -r requirements.txt
```

## 🏃 Initialization

### Launch the UI
```bash
python gradio_app.py
```

### Launch the API
```bash
python fastapi_app.py
```

## 🔬 How it Works

The classifier uses two main features:
1. **Texture**: Smooth or Bumpy
2. **Color**: Red or Orange

The model then predicts whether the fruit is an **Apple** or an **Orange**.
