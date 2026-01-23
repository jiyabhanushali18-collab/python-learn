num = 0
print("hii")
age = 20
def genumber():
    number = int(input("Enter a number: "))
    return number

def checkoddeven(number):
 return bool(number % 2 == 0)
def main():
greet()
upper_limit = getnumber()
for num in range(1,upper_limit+1):
if checkoddeven(num)%2 :
print(f"{num} is Even")
else:
print(f"{num} is Odd")

number=int(input("Enter a number: "))