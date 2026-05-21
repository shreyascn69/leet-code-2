nums  = [9,3,5,4,7,8,1]

target = 24
n = len(nums)

for i in range(n):
    for j in range(i+1,n):
        for k in range(i+2,n):
        
            if nums[i]+nums[j]+nums[k] == target:
                print([i,j,k])
    


nums1 = [1,2]
nums2 = [3,4,5]

n = nums1 + nums2

n.sort()

mid = len(n)//2

if len(n) % 2 == 0:
    median = (n[mid-1] + n[mid]) / 2
else:
    median = n[mid]

print(median)
