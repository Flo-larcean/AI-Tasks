import matplotlib.pyplot as plt
from sklearn.datasets import fetch_openml
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

print(" Task 1: MNIST Digit Recognition ")

print("Status: Downloading dataset...")
mnist = fetch_openml('mnist_784', version=1, as_frame=False, parser='auto')

X, y = mnist["data"], mnist["target"]

X = X / 255.0
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Status: Training model to distinguish digits")

model = LogisticRegression(
    max_iter=100,
    solver='sag',
    tol=0.1
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print(f"\nOverall Model Accuracy: {accuracy_score(y_test, predictions) * 100:.2f}%")

print("\nPerformance breakdown per digit:")
print(classification_report(y_test, predictions))

print("\nSample Distinctions:")
for i in range(5):
    print(f"Image {i+1}: AI identified this as [{predictions[i]}], Actual Label: [{y_test[i]}]")

    plt.imshow(X_test[i].reshape(28, 28), cmap='gray')
    plt.title(f"Predicted: {predictions[i]}")
    plt.axis('off')
    plt.show()
