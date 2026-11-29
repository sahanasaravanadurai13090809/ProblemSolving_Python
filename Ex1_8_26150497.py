'''
Write a Python program to calculate the kinetic energy, potential energy and total 
mechanical energy of an object. Consider an object of mass 10 kg, moving with a velocity 
of 12 m/s, at a height of 8 m above the ground. Take the acceleration due to gravity as 9.8
m/s². Calculate and display the kinetic energy, potential energy and total mechanical 
energy.
'''

mass=float(input("Enter mass"))
vel=float(input("Enter velocity"))
hei=float(input("Enter height"))
ke=float(0.5*mass*vel*vel)
pe=float(mass*9.8*hei)
tkne=ke+pe
print("Kinetic energy : " , ke)
print("Potential energy : " , pe)
print("Total kinetic energy : " , tkne)
