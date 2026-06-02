import numpy as np
from sklearn.metrics import precision_score, recall_score

N = int(input())

ground_truth = []
predicted = []

for i in range(N):
    x = int(input())
    y = int(input())

    ground_truth.append(x)
    predicted.append(y)

ground_truth = np.array(ground_truth)
predicted = np.array(predicted)

precision = precision_score(ground_truth, predicted)
recall = recall_score(ground_truth, predicted)

print("Precision:", precision)
print("Recall:", recall)
