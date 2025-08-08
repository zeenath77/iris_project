# import streamlit as st
# import numpy as np
# from joblib import load
# from urllib import request
# import streamlit as st
# import requests

# # Load the trained model
# model = load("C:/Users/zeena/OneDrive/Desktop/apiproject/apiproject_iris.pkl")
# species = ["setosa", "versicolor", "virginica"]

# # Main Title
# st.title("🌺🌺 Welcome to Iris Flower Species Prediction 🌺🌺 ")


# # Sidebar for input
# st.sidebar.header("Enter Your Inputs")

# sl=st.sidebar.slider("Sepal_length",0.0,10.0)

# sw=st.sidebar.slider("sepal_",0.0,10.0)

# pl=st.sidebar.slider("petal_length",0.0,10.0)

# pw=st.sidebar.slider("petal_width",0.0,10.0)

# btn=st.sidebar.button("Submit")



# btn=st.sidebar.button("Submit")

# data={
#     "sepal_length":sl,
#     "sepal_width":sw,
#     "petal_length":pl,
#     "petal_width":pw
# }

# if btn:
#     st.write("Sepal length : ",sl)
#     st.write("Sepal length : ",sw)
#     st.write("Sepal length : ",pl)
#     st.write("Sepal length : ",pw)

# p=st.button("Predict")

# data={
#     "sepal_length":sl,
#     "sepal_width":sw,
#     "petal_length":pl,
#     "petal_width":pw
# }

# res=requests.post("http://127.0.0.1:8000/prd")
# result=res.json()
# st.write(result["Predicted_Species"])

# # Predict button
# if st.sidebar.button("🔍Predict"):
#     input_data = np.array([[sepal_length, sepal_width, petal_length, petal_width]])
#     prediction = model.predict(input_data)[0]
#     st.success(f"🌼 Predicted Species: **{species[int(prediction)]}**")
#-----------------------------------------------------------------------------------------------

import streamlit as st
import numpy as np
from joblib import load
import requests

# Load the trained model
model = load("C:/Users/zeena/OneDrive/Desktop/apiproject/apiproject_iris.pkl")
species = ["setosa", "versicolor", "virginica"]

# Main Title
st.title("🌺🌺 Welcome to Iris Flower Species Prediction 🌺🌺")

# Sidebar for input
st.sidebar.header("Enter Your Inputs")
sl = st.sidebar.slider("Sepal Length", 0.0, 10.0)
sw = st.sidebar.slider("Sepal Width", 0.0, 10.0)
pl = st.sidebar.slider("Petal Length", 0.0, 10.0)
pw = st.sidebar.slider("Petal Width", 0.0, 10.0)

# Single unique submit button
submit_btn = st.sidebar.button("Submit", key="submit_sidebar")

if submit_btn:
    st.write("Sepal Length: ", sl)
    st.write("Sepal Width: ", sw)
    st.write("Petal Length: ", pl)
    st.write("Petal Width: ", pw)

# Separate Predict button in main area
predict_btn = st.button("Predict", key="predict_main")

if predict_btn:
    # Prepare data to send
    data = {
        "sepal_length": sl,
        "sepal_width": sw,
        "petal_length": pl,
        "petal_width": pw
    }

    # Make API call
    res = requests.post("https://api-iris-n7e4.onrender.com/predict", json=data)

    if res.status_code == 200:
        result = res.json()
        st.success(f"🌸 Predicted Species: {result.get('Predicted_Species')}")

    else:
        st.error("❌ Failed to get prediction from API")



