a=10/3
print("error value in raw decimal in python = ",a) # 3.3333333333333335

import decimal

a=10.25

x= decimal.Decimal(10.25)
print("decimal value = ",x) #10.25

print("square root value = ",x.sqrt()) #3.201562118716424343244108837

x1=x.exp()
print("exponent value = ",x1) #28282.54192033497908989374577

x2=x.ln()
print("ln value = ",x2) # 2.327277705584417185032299130

x3=x.log10()
print("log base 10 value = ",x3) # 1.010723865391773104081934061

# as_tuple = returns tuple (sign , digits , exponent)
x4=x.as_tuple()
print("Using as_tuple value = ",x4) # DecimalTuple(sign=0, digits=(1, 0, 2, 5), exponent=-2)

y= decimal.Decimal(-a)
y1 = y.as_tuple()
print("Using tuple for negative value = ",y1) # DecimalTuple(sign=1, digits=(1, 0, 2, 5), exponent=-2)

# fma (a,b) -> fused multiply , it computes (num*a)+b
x5 = x.fma(10,5)
print("Use of fma value = ",x5) #107.50

# compare() returns 1 if a > b , else -1 if a < b , else 0 if a = b
x6 = x.compare(y)
print("Comparison = ",x6) # 1

# copy_abs() prints the absolute value of decimal argument
x7 = y.copy_abs()
print("Absolute value = ",x7) # 10.25

# copy_negate() this function prints the negation of decimal arguments
x8 = x.copy_negate()
print("negative value of x = ",x8) # -10.25

# max() -> this function computes maximum of 2 decimal numbers
x9 = x.max(y)
print("Maximum value = ",x9) # 10.25

# min() -> this function computes maximum of 2 decimal numbers 
x10 = x.min(y)
print("Minimum value = ",x10) # -10.25 