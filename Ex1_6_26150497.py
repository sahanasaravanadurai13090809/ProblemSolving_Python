'''
An electrical engineering lab is analyzing an AC circuit where the voltage and current are 
represented as complex numbers, since they have both magnitude and phase. Given the 
voltage V = 8 + 6j volts and the current I = 3 − 4j amperes, the lab needs to compute the 
impedance-related quantities for their report. Develop a program to compute the sum, 
difference and product of V and I, and the magnitude of V, also print the real and 
imaginary parts of V (Hint: magnitude using abs())
'''

V=complex(input("Enter 1st number"))
I=complex(input("Enter 2nd number"))
sum1=complex(V+I)
if abs(V)>abs(I):
          diff=complex(V-I)
else:
          diff=complex(I-V)
prod=complex(V*I)
mag=abs(V)
print(sum1)
print(diff)
print(prod)
print(V.real)
print(V.imag)
