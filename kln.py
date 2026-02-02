inputs  = [1, 0]
weights = [0.8, -0.5]
bias    = -0.2
output  = 1

def neuron(inputs, weights, bias):
    total = 0
    for i in range(len(inputs)):
        total += inputs[i] * weights[i]
    total = total + bias
    return total
    # if total > 0:
    #     return 1
    # else:
    #     return 0


print(neuron(inputs, weights, bias))