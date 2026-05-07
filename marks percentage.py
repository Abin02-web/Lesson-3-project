print("Enter marks for all subjects (Out of 100)")
maths=int(input("Enter Maths marks: "))
english=int(input("Enter English marks: "))
science=int(input("Enter Science marks: "))
ss=int(input("Enter Social Studies marks: "))

sum=maths+english+science+ss
print("Total marks scored:", sum)

p=(sum/400)*100
print("Percentage =", p)