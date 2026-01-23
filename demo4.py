def main():
    num=[1, 3, 5, 6, 7,7,3,5,5,5,8]
    majority_element = max(set(num), key=num.count)
    print(f"The majority element is: {majority_element}")   
if __name__ == "__main__":
    main()