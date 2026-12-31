nums = [2,8,2,8,2]

target = 10

for i in range(len(nums)):

    for j in range(i+1, len(nums)):

        current = nums[i] + nums[j]

        if target == current:

            print([i,j])
            break

                   