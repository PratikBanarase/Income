import streamlit as st
import numpy as np
from sklearn.cluster import KMeans

# --------------------
# Streamlit App
# --------------------
st.title("Customer Clustering App")
st.write("Enter Age and Income to get the Cluster")

# Input fields
age = st.number_input("Enter Age", min_value=1, max_value=100, value=25)
income = st.number_input("Enter Annual Income (in thousands)", min_value=1, max_value=500, value=50)

# Dummy data to train KMeans
# In real project, replace with dataset
data = np.array([
    [20, 30],
    [25, 45],
    [30, 50],
    [35, 65],
    [40, 70],
    [45, 80],
    [50, 90],
    [55, 110],
    [60, 120]
])

# Train K-Means with 3 clusters
kmeans = KMeans(n_clusters=3, random_state=42)
kmeans.fit(data)

# Predict for user input
user_data = np.array([[age, income]])
cluster = kmeans.predict(user_data)[0]

# Output
st.subheader("Predicted Cluster")
st.success(f"User belongs to Cluster: **{cluster}**")
