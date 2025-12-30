from knn import KNN
from sklearn.datasets import load_iris
import numpy as np
from sklearn.model_selection import train_test_split


iris = load_iris()

X = iris.data
y = iris.target 

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)



test1 = KNN(k=200)
test1.fit(X_train , y_train)
prediction = test1.predict(X_test)
acc = np.sum(prediction == y_test) / len(y_test)
print(acc)