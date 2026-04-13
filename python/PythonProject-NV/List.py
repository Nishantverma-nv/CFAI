# color=["red", "blue", "white","blue","yellow"]
# # print(color)
# color.append("green")
# # print(color)
# a=[1,2,3]
# a.append(4)
# a.clear()
# print(a)
# colornew=color.copy()
# print(colornew)
# print(color.count("blue"))
# print(color.index("blue"))
# x=color.index("blue",2)
# print(x)
# color.insert(5,"black")
# print(color)
# # # color.pop(red)
# # print(color)
# color.reverse()
# print(color)
# color.sort()
# print(color)
# #access items: list items are indexed and you can access them by refering to the index
# sub=["math","dsa","cfai"]
# print(sub[1])
# #negative indeing means staer from the end -1 refers to the last  item,-2 refers to second last
# print(sub[-2])
# num=[1,2,3,4,5]
# print(num[2:4])#from a to n-1
# print(num[:4])
# cities=["delhi","mumbai","chennai"]
# cities[2]="hyderabad"
# print(cities)
# nums=[1,2,3,4,5]
# nums[1:3]=[20,30]
# print(nums)
# nums[1:3]=[20,30,40,50]#replaced 1 item with multiple
# print(nums)
# nums[1:5]=[20,30]
# print(nums)
# print(num+nums)
# print(num*2)
# print(6 in num)
# numbers=(1,2,3,4,5,6,7)
# print(numbers)
# pos=[0,1]
# print(pos[0])
# print(pos[1])
# grid=[
#     [1,2],
#     [3,4],
# ]
# print(grid[0][1])
# print(grid[1][1])
#
# position=[2,3]
# print(position[0])
# print(position[1])
#
# moves=["Right","Down","Left","Up"]
# first_moves=moves[1:2]
# print(first_moves)
# path=[]
# path.append([0,0])
# path.append([0,1])
# print(path)
# move=["right","left"]
# move.insert(1,"down")
# print(move)
# move1=["right"]
# move1.extend(["down","left"])
# print(move1)

# paths=[[0,0],[0,1],[1,1],[1,2]]
# for position in paths:
#     print(position)
#
# steps=[2,1,6,3]
# steps.sort()
# print(steps)
#
# new_steps=sorted(steps)
# print(new_steps)

# path=[[0,0],[0,1],[1,0]]
# for pos in path:
#     print("position",pos)
#
visited={(0,0),(0,1),(1,0),(1,1)}
for pos in visited:
    print(pos)