
import streamlit as st
import pandas as pd

from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier

@st.cache_data
def load_data():
    iris = load_iris()

    df = pd.DataFrame(
        iris.data,
        columns=iris.feature_names
    )

    df["species"] = iris.target

    return df, iris.target_names

df, target_names = load_data()

# Features and target
X = df.drop("species", axis=1)
y = df["species"]

# Train model
model = RandomForestClassifier(random_state=42)
model.fit(X, y)

# Streamlit UI
st.title("Iris Flower Prediction")

st.sidebar.title("Input Features")

sepal_length = st.sidebar.slider(
    "Sepal Length",
    4.0, 8.0, 5.0
)

sepal_width = st.sidebar.slider(
    "Sepal Width",
    2.0, 4.5, 3.0
)

petal_length = st.sidebar.slider(
    "Petal Length",
    1.0, 7.0, 2.0
)

petal_width = st.sidebar.slider(
    "Petal Width",
    0.1, 2.5, 1.0
)

# Prediction
input_data = [[
    sepal_length,
    sepal_width,
    petal_length,
    petal_width
]]

if st.button("Predict"):
    prediction = model.predict(input_data)

    st.success(
        f"Predicted Flower: {target_names[prediction[0]]}"
    )
