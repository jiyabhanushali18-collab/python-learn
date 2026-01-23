def main():
    num = [1, 3, 5, 6, 7]
    number = int(input("Enter a number to search index no: "))

    if number in num:
        index_no = num.index(number)
        print(f"{number} is found at index no: {index_no}")
    else:
        print(f"{number} is not found in the list")

if __name__ == "__main__":
    main()
