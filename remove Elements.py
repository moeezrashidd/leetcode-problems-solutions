nums=[1,2,4,3,5,3,3,3,3,3]
val = 3
for i in range(len(nums)-1,-1,-1):
    if nums[i] == val:
        del nums[i]
        
        print(nums)
    
        
        
