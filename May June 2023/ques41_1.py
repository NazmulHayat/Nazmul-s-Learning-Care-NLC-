def PrintArray(arr):
    for x in arr:
        print(x, "", end = "")


def LinearSearch(arr, target):
    count = 0
    for x in arr:
        if x == target:
            count += 1
    return count


DataArray = []

try:
    File = open("Data.txt", "r")

    for line in File:
        DataArray.append(int(line))
    
    File.close()
    
except:
    print("Could not find the file")

PrintArray(DataArray)

x = int(input("Enter a number from 0 to 100: "))
while x < 0 or x > 100:
    x = int(input("Enter a number from 0 to 100: "))

ans = LinearSearch(DataArray, x)

print("The number ", x, " is found ", ans, " times")





    
