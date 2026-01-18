from sklearn.datasets import load_iris
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
import pickle

# Load Iris dataset
iris = load_iris()
X = iris.data
y = iris.target

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ONE MODEL - SVC (NO kernel specified)
model = SVC()
model.fit(X_train, y_train)

# Save model
with open("iris_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("✅ Model saved as iris_model.pkl")
