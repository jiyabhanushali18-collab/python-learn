def main():
    num=[1,4,2]

    from itertools import permutations
    perm = permutations(num)    
    for p in perm:
        print(p)
if __name__ == "__main__":
    main()    