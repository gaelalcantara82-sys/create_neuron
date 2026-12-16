def weighted_sum(neuron, inputs):
    result = 0
    for index, input in enumerate(inputs):
        result=input * neuron["weights"][index] + result #neuron["weights"][index] Esto lo hacemos para acceder al mismo indice dentro de weights que en inputs. Weights es la una clave del diccionario neuron.
    result += neuron["bias"]
    return result    