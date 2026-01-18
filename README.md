# 🌸 Iris Flower Prediction App

A machine learning web application that predicts iris flower species based on sepal and petal measurements using Support Vector Classification (SVC).

## 🚀 Features

→ **Real-time predictions** using trained ML model  
→ **Interactive web interface** built with Streamlit  
→ **Three iris species classification**: Setosa, Versicolor, Virginica  
→ **Simple input**: Sepal length, width and Petal length, width  

## 📦 Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd iris
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## ▶️ Usage

Run the Streamlit app:
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## 📁 Project Structure

```
iris/
├── app.py              # Streamlit web application
├── iris_train.py       # Model training script
├── iris_model.pkl      # Trained model (generated)
├── requirements.txt    # Python dependencies
├── README.md          # This file
└── .gitignore         # Git ignore rules
```

## 🧠 Model Details

→ **Algorithm**: Support Vector Classifier (SVC)  
→ **Dataset**: Iris flower dataset (150 samples)  
→ **Features**: Sepal length, sepal width, petal length, petal width  
→ **Target**: 3 iris species (Setosa, Versicolor, Virginica)  
→ **Accuracy**: ~96-100% on test set  

## 🔧 Training the Model

To retrain the model:
```bash
python iris_train.py
```

This generates `iris_model.pkl` which is loaded by the web app.

## 🛠️ Dependencies

→ **streamlit** - Web framework  
→ **scikit-learn** - Machine learning library  
→ **numpy** - Numerical computing  
→ **pickle** - Model serialization (built-in)

## 📝 License

MIT License