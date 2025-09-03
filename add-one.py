# Input: 
# Output: [4,3,2,2]
# Explanation: The array represents the integer 4321.
# Incrementing by one gives 4321 + 1 = 4322.
# Thus, the result should be [4,3,2,2].
digits = [6,1,4,5,3,9,0,1,9,5,1,8,6,7,0,5,5,4,3]
newList =[]
x=0
def addOne(x):
    if len(digits) ==0:
        print([])
    for i in digits:
        x= x * 10 + i 
    x= str(x+1)
  
    for i in x:
        # i = x % 10
        # x= x/10
        i=int(x[-1])
        x=x[:-1]
        print(x)
        newList.insert(0 , i)
        print(newList)

    return newList

addOne(x)    