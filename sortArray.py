from numpy import random

randomArray = random.randint(100, size=(10))

print("Original array is:", randomArray)

x = len(randomArray) 
for i in range(x):
    for j in range(0, x-i-1):
        if randomArray[j] > randomArray[j+1]:
            randomArray[j], randomArray[j+1] = randomArray[j+1], randomArray[j]

print("Sorted array is:", randomArray)