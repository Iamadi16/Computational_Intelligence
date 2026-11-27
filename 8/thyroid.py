import random
import math
import pandas as pd

input_data = pd.read_excel("Thyroid_Dataset:\\thyroidInputs.xlsx")
output_data = pd.read_excel("Thyroid_Dataset:\\thyroidTargets.xlsx")
training_data = [input_data,output_data]

input_len = len(input_data)
hidden_len = len(input_data) / 3
y_len = 3

def initialize_weights(rows, cols):
    return [
        [random.gauss(0, math.sqrt(2 / rows)) for _ in range(cols)]
        for _ in range(rows)
    ]

w1 = initialize_weights(input_len, hidden_len)
w2 = initialize_weights(hidden_len, y_len)

b1 = [0.01] * hidden_len
b2 = [0.01] * y_len

alpha = 0.01
epochs = 1000

def relu(x):
    return max(0,x)

def softmax(values):
    max_values = max(values)
    normalize_val = [math.exp(x - max_values) for x in values]
    total = sum(normalize_val)
    return [x / total for x in normalize_val]

def back(inputs):
    z1 = [sum(inputs[i] * w1[i][j] for i in range(input_len)) + b1[j]
          for j in range(hidden_len)]
    y1 = [relu(x) for x in z1]

    z2 = [sum(y1[i] * w2[i][j] for i in range(hidden_len)) + b2[j]
          for j in range(y_len)]
    y2 = softmax(z2)

    return z1 , y1 , y2

for epoch in range(epochs):
    random.shuffle(training_data)
    loss = 0

    for inputs, targets in training_data:
        z1, y1, output = back(inputs)

        error_z2 = [output[i] - targets[i] for i in range(y_len)]
        error_z1 = [sum(error_z2[k] * w2[j][k] for k in range(y_len)) 
                    * (1 if z1[j] > 0 else 0) for j in range(hidden_len)]

        for i in range(hidden_len):
            for j in range(y_len):
                w2[i][j] -= alpha * y1[i] * error_z2[j]
        for j in range(y_len):
            b2[j] -= alpha * error_z2[j]

        for i in range(input_len):
            for j in range(hidden_len):
                w1[i][j] -= alpha * inputs[i] * error_z1[j]
        for j in range(hidden_len):
            b1[j] -= alpha * error_z1[j]

        loss -= sum(targets[i] * math.log(max(output[i] , 1e-10))
                    for i in range(y_len))
    
    if (epoch + 1) % 200 == 0:
        print(f"Epoch {epoch + 1}",
              f"Loss: {loss/len(training_data):.4f}")
print("training completed")

def predict(inputs):
    _, _, output = back(inputs)
    return output

def recognize():
    proba = predict(inputs)

    if proba[0] >= proba[1] and proba[0] >= proba[2]:
        print(text=f"result: Normal({proba[0] * 100:.2f}%)")
    elif proba[1] >= proba[0] and proba[1] >= proba[2]:
        print(text=f"result: Hyperfunction({proba[1] * 100:.2f}%)")
    else:
        print(text=f"result: Subnormal functioning({proba[2] * 100:.2f}%)")