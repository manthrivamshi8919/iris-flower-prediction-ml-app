import streamlit as st
import pickle
import numpy as np

# Load saved model
with open("iris_model.pkl", "rb") as file:
    model = pickle.load(file)

st.title("🌸 Iris Prediction App")
st.write("Machine Learning Model: SVC (Default - No Kernel)")

# User Inputs
sepal_length = st.number_input("Sepal Length", min_value=0.0, step=0.1)
sepal_width = st.number_input("Sepal Width", min_value=0.0, step=0.1)
petal_length = st.number_input("Petal Length", min_value=0.0, step=0.1)
petal_width = st.number_input("Petal Width", min_value=0.0, step=0.1)

if st.button("Predict"):
    input_data = np.array([[sepal_length, sepal_width, petal_length, petal_width]])
    prediction = model.predict(input_data)

    flower_names = ["Setosa", "Versicolor", "Virginica"]
    st.success(f"🌼 Predicted Flower: {flower_names[prediction[0]]}")
