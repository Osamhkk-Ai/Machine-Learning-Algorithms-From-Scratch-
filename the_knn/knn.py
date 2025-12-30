import numpy as np
from collections import Counter

def euclidean_distances(x1 , x2):
    # x1 is a new data point
    # x2 is an existing (training) data point
    # we subtract x2 from x1 to get the difference in each feature (dimension)
    # we square (**2) the differences to remove negative values and emphasize larger gaps
    # we sum all squared differences to combine all features into one value
    # finally, we take the square root to get the actual Euclidean distance
    return np.sqrt(np.sum((x1 - x2)**2))



class KNN:
    def __init__ (self , k=3):
        # Initialize the KNN classifier
        # k represents the number of nearest neighbors to consider
        # The default value of k is set to 3
        self.k = k

    

    
    def fit(self , X , y):
        # X contains the training samples (features)
        # y contains the corresponding labels for each training sample
        self.X_train = X
        self.y_train = y





    def _predict(self , x):
        # x here is the new data point we try to predict
        # we calculate the distence beetween the new point and othere point
        distances = [euclidean_distances(x, x_train) for x_train in self.X_train]

        # After computing the distances, for example: [2.5, 0.8, 1.2]
        # np.argsort sorts the distances from smallest to largest,
        # but returns their indices instead of the actual values, [1, 0, 3]
        # By slicing [:self.k], we select the indices of the k nearest neighbors
        k_index = np.argsort(distances)[:self.k]


        # Now we take each index in k_index (e.g. [1, 0, 3])
        # and retrieve the corresponding labels from y_train
        # for example: indices [1, 0, 3] -> labels ['Dog', 'Dog', 'Cat']
        k_nearest_label = [self.y_train[i] for i in k_index]


        # now we use Counter its like the mode which select the item with most appear
        # so we have ['Dog', 'Dog', 'Cat'] and we apply Counter so it will say [('Dog', 2)]
        # and then we put it to the most_common var
        most_common = Counter(k_nearest_label).most_common(1)

        # here we take out the value from this [('Dog', 2)] by using most_common[0][0]
        return most_common [0][0]






    def predict(self , X):
        # here we use the same _predict function, but X here is a set of new data
        # then we put all the predicted labels in a list
        predicted_labels = [self._predict(x) for x in X]

        return np.array(predicted_labels)

        

