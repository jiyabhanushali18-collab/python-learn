def main():
    input=[1,4,2]
    permatutions = []
    for i in range(len(input)):
        for j in range(len(input)):
            for k in range(len(input)):
                if i != j and j != k and i != k:
                    permatutions.append((input[i],input[j],input[k]))   
    print("The permatutions are:",permatutions)
if __name__ == "__main__":
    main()