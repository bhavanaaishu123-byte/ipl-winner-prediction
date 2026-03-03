# 🏏 IPL Winner Prediction using Machine Learning

A Machine Learning project that predicts the winning team of a match in the Indian Premier League (IPL) using historical match data.

---

## 📌 Project Overview

This project uses past IPL match data (last 5 seasons) to train a Random Forest Classification model that predicts the match winner based on:

- Team 1
- Team 2
- Toss Winner
- Toss Decision

The model performs:
- Data preprocessing
- Label encoding
- Train-test splitting
- Model training
- Model evaluation
- Manual prediction system

---

## 🧠 Machine Learning Model Used

- ✅ Random Forest Classifier
- 📊 Train-Test Split: 80% Training / 20% Testing
- 📈 Evaluation Metric: Accuracy Score

---

## 🔧 Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn

---

## 📂 Project Structure

IPL-Winner-Prediction/
│
├── ipl_prediction.py
├── matches.csv
├── README.md

---

## 🚀 How to Run the Project

### 1️⃣ Install Dependencies

pip install pandas scikit-learn numpy

### 2️⃣ Run the Model

python ipl_prediction.py

---

## 🖥️ Manual Prediction Feature

After training, the model allows users to:

- Enter Team 1
- Enter Team 2
- Enter Toss Winner
- Enter Toss Decision (bat/field)

The system then predicts the winning team.

---

## 📊 Key Learning Outcomes

- Data Cleaning & Filtering
- Label Encoding for Categorical Data
- Feature Engineering Basics
- Model Training & Evaluation
- Real-world Sports Analytics Application

---

## 🔮 Future Improvements

- Add more features (venue, player stats, match location)
- Deploy as a Streamlit Web App
- Improve accuracy using XGBoost
- Add visualization (Confusion Matrix, Accuracy Graph)
- Save trained model using joblib

---

## 📌 Author

Bhavana Kanchi  
Aspiring Data Scientist | Machine Learning Enthusiast  

---

⭐ If you found this project interesting, feel free to star the repository!
