def main():
    a = [2,3,3,5,7,8,9]
    user_input = int(input("Enter a number to find addition of index of two numbers: "))
    for i in range(len(a)):
        for j in range(i+1, len(a)):
            if a[i] + a[j] == user_input:
                print(f"Numbers found: {a[i]} (index {i}) + {a[j]} (index {j}) = {user_input}")
                print(f"Sum of their indices: {i + j}")
if __name__ == "__main__":
    main()
    
    