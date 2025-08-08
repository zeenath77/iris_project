import numpy as np
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split  
import joblib

# Load dataset
df = load_iris()
data = df.data
label = df.target

# Split into training and testing sets
x_train, x_test, y_train, y_test = train_test_split(data, label, test_size=0.2)

# Create and train the model
ml = RandomForestClassifier()
ml.fit(x_train, y_train)

joblib.dump(ml,"C:/Users/zeena/OneDrive/Desktop/apiproject/apiproject_iris.pkl")


