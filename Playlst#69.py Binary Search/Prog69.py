
pos = -1

def search(list, n):


# Using While Loop
    l = 0
    u = len(list)-1

    while l <= u:
        mid = (l+u) // 2

        if list[mid] == n:
            globals()['pos'] = mid
            return True
        else:
            if list[mid] < n:
                l = mid+1
            else:
                u = mid-1

    return False


#Using For Loop
    # l = 0
    # u = len(list) - 1

    # for i in range(len(list)):  
    #     mid = (l + u) // 2

    #     if list[mid] == n:
    #         globals()['pos'] = mid
    #         return True
    #     elif list[mid] < n:
    #         l = mid + 1
    #     else:
    #         u = mid - 1

    #     if l > u:  
    #         break

    # return False


list = [4,7,8,12,45,99,102,702,10987,56666]
n = 12

if search(list, n):
    print("Found at ",pos+1)  #Found at  4
else:
    print("Not Found")