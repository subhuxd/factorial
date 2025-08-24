n = int(input("enter the factorial of"))
original_n = n
factorial = 1
while n >= 1:
    factorial = factorial * n
    n = n -1
print(f"factorial of {original_n} is ",factorial)
def retseries(init,step):
    return init,init+step,init+2*step,init+3*step
ini = int(input("enter the initial value of the AP series"))
st = int(input("enter the step value of the AP series"))
print("series eith initial value",ini,"&stepvalue",st, "goes as:")
t1,t2,t3,t4 = retseries(ini,st)
print(t1,t2,t3,t4)