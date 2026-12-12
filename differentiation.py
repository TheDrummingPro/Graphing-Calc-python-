import numpy as np
import matplotlib.pyplot as plt
import sympy

def askParameters(): #get high and low x values, find how many points to create
    xVal = 100
    yVal = 100
    xLow = xVal*-1
    xHigh = xVal
    prod = xVal**2
    if prod <= 0:
        prod = prod*-1
    xResolution = (prod)*500

    return(xResolution, xVal, yVal)

def equationType(): #type of equation
    typeEquation = "q"
    return(typeEquation)

def equationCu():
    print("Enter Equation in the form: y = ax^3 + bx^2 + cx + d ")
    a = float(input("Enter value for a "))
    b = float(input("Enter value for b "))
    c = float(input("Enter value for c "))
    d = float(input("Enter value for d "))

    return(a, b, c, d)

def equationQ(): #the values you would like for a quadratic graph
    print("Enter Equation in the form: y = ax^2 + bx + c ")
    a = float(input("Enter value for a "))
    b = float(input("Enter value for b "))
    c = float(input("Enter value for c "))

    return(a, b, c)

def plotGraph(): #takes previous info and plots the graph accordingly
    xResolution, xVal, yVal = askParameters()
    xLow = xVal*(-1)
    xHigh = xVal
    x = np.linspace(xLow, xHigh, xResolution)
    typeEquation = equationType()
    xLimH = 40
    xLimL = -(xLimH)
    yLimH = 30
    yLimL = -(yLimH)


    if typeEquation == "q": #quadratic option
        a, b, c = equationQ()
        y = a*(x**2) + b*(x) + c
        plt.plot(x, y)
        x1 = float(input("What x value would you like to differentiate at? "))
        
        m = 2*a*x1 + b
        y1 = a*(x1**2) + b*(x1) + c

        print(x1, y1)

        c1 = m*(-x1) + y1

        y = m*x + c1
        plt.plot(x, y, color="green")
        

    elif typeEquation == "cu": #cubic option
        a, b, c, d = equationCu()
        y = a*(x**3) + b*(x**2) + c*(x) + d
        plt.plot(x, y)
    
    plt.xlabel("x-axis") #axes
    plt.ylabel("y-axis")
    
    plt.xlim(xLimL, xLimH) #need ratio of 4:3 for equal viewing proportions
    plt.ylim(yLimL, yLimH) #circle equations will edit these values to keep the ratio while placing the graph at the correct centre

    plt.axhline(0, color="black")  # x-axis
    plt.axvline(0, color="black")  # y-axis

    plt.grid()
    plt.show()

plotGraph()
