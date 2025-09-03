nums = [1,3,5,6]
target = 7 

def findInsert(nums):
    if nums[len(nums) -1] < target:
        return len(nums)
    if nums.__contains__(target) :
        return nums.index(target)
    else:
        for i in range(len(nums)):
            if nums[i] > target:
                return i
                
               
            
           
findInsert(nums)
    
    
    # this is solution of 100 beats
        
       
         