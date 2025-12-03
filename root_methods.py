
# root_methods.py
import math

def bisection(f,a,b,tol=1e-10,maxiter=200):
    fa,fb=f(a),f(b)
    if fa*fb>0: 
        raise ValueError("Signos iguales en extremos")
    for k in range(1,maxiter+1):
        c=(a+b)/2; fc=f(c)
        if abs(fc)<tol or abs(b-a)/2<tol:
            return c,k
        if fa*fc <= 0:
            b=c; fb=fc
        else:
            a=c; fa=fc
    return c,maxiter

def newton(f,df,x0,tol=1e-12,maxiter=200):
    x=x0
    for k in range(1,maxiter+1):
        fx=f(x); dfx=df(x)
        if abs(fx)<tol: return x,k
        if dfx==0: raise ZeroDivisionError("Derivada cero")
        x=x-fx/dfx
    return x,maxiter

def secant(f,x0,x1,tol=1e-12,maxiter=200):
    f0,f1=f(x0),f(x1)
    for k in range(1,maxiter+1):
        if abs(f1)<tol: return x1,k
        denom=f1-f0
        if denom==0: raise ZeroDivisionError("Denominador cero")
        x2=x1 - f1*(x1-x0)/denom
        x0,x1,f0,f1=x1,x2,f1,f(x2)
    return x1,maxiter

def f1(x): return x**3 - math.exp(0.8*x) - 20
def df1(x): return 3*x**2 - 0.8*math.exp(0.8*x)

def f2(x): return 3*math.sin(0.5*x) - 0.5*x + 2
def df2(x): return 1.5*math.cos(0.5*x) - 0.5

def f3(x): return x**3 - x**2*math.exp(-0.5*x) - 3*x + 1
def df3(x): return 3*x**2 - (2*x*math.exp(-0.5*x) - 0.5*x**2*math.exp(-0.5*x)) - 3

def f4(x): return math.cos(x)**2 - 0.5*x*math.exp(0.3*x) + 5
def df4(x): return -2*math.cos(x)*math.sin(x) - 0.5*math.exp(0.3*x) - 0.15*x*math.exp(0.3*x)

