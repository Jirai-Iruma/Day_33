def main():
    date = str(input("Enter a date\n"))

    change = date.split("/")

    for every in range(len(change)):
        if len(change[every]) == 1:
            change[every] = "0" + change[every]


    print("{}/{}/{}".format(change[1],change[0],change[2]))


def binary():
    list_b = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29]
    min = 0
    max = 29
    mid = (min+max)/2
    found = False


    search = int(input("tell me a number: \n"))
    
    while min<=max:
        
        mid = (min+max) //2
        
        if list_b[mid] == search:
            found=True
            break;

        elif list_b[mid] < search:
            min = mid +1

        else:
            max = mid-1

    if found:
        print(f"position = {list_b[mid]}")
    else:
        print("number not found.")
        

if __name__ == '__main__':
    # main()
    binary()
