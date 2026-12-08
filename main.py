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
    typeEquation = input("What format of equation would you like (l = linear, q = quadratic, cu = cubic, c = circle) ")
    
    return(typeEquation)

def equationL(): #the values you would like for a linear graph
    print("Enter Equation in the form: y = mx + c ")
    m = float(input("Enter value for m "))
    c = float(input("Enter value for c "))

    return(m, c)

def equationCu():
    print("Enter Equation in the form: y = ax^3 + bx^2 + cx + d ")
    a = float(input("Enter value for a "))
    b = float(input("Enter value for b "))
    c = float(input("Enter value for c "))
    d = float(input("Enter value for d "))

    return(a, b, c, d)

def equationC(): #the values you would like for a circle graph
    print("Enter Equation in the form: (x - a)^2 + (y - b)^2 = r^2 ")
    a = float(input("Enter value for a "))
    b = float(input("Enter value for b "))
    rFormat = input("r or r^2 value to input? (r or r2) ")

    if rFormat == "r":
        r = float(input("Enter value for r "))
        r2 = r**2
    else: 
        r2 = float(input("Enter value for r^2 "))
    
    return(a, b, r2)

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
    xLimL = -40
    yLimH = 30
    yLimL = -30

    if typeEquation == "l": #linear option
        m, c = equationL()

        y = m*x + c
        plt.plot(x, y)   

    elif typeEquation == "c": #circular option
        a, b, r2 = equationC()

        y = b + (r2 - (x - a)**2)**0.5 #upper half of circle
        plt.plot(x, y, color="blue")
        y = b - (r2 - (x - a)**2)**0.5 #lower half of circle
        plt.plot(x, y, color="blue")

        yLow = yVal*-1
        yHigh = yVal
        prod = yVal**2
        yResolution = (prod)*100
        y = np.linspace(yLow, yHigh, yResolution)

        x = a + (r2 - (y - b)**2)**0.5 #right half of circle
        plt.plot(x, y, color="blue")
        x = a - (r2 - (y - b)**2)**0.5 #left half of circle
        plt.plot(x, y, color="blue")

        xLimL = -(r2**0.5)*(8/4)
        xLimH = (r2**0.5)*(8/4)
        yLimL = -(r2**0.5)*(6/4)
        yLimH = (r2**0.5)*(6/4)

        xLimL += a
        xLimH += a
        yLimL += b
        yLimH += b

    elif typeEquation == "q": #quadratic option
        a, b, c = equationQ()
        y = a*(x**2) + b*(x) + c
        plt.plot(x, y)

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