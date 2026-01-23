def main():
    input=[1,3,5,6,7]
    number=int(input("Enter a number to search index no: "))
    if number in input:
        index_no=input.index(number)
        print("Index no of",number,"is:",index_no)
    else:
        print(number,"is not found in the list")
if __name__ == "__main__":
    main()