#for循环：遍历输入的字符串
# msg = "hellow_三水"
# for name in msg:
#     print(name)
# else:
#     print("循环结束")

# 案例：计算1-100的所有奇数的和
# total = 0
# for i in range(1,101):
#     if(i%2==1):
#         total += i
# print("合计:",total)
# print(f"合计：{total}")

# m = int(input("长"))
# n = int((input("宽")))
# for i in range(n):
#     for j in range(m):
#         print("*",end="")
#     print("")

#打印99乘法表
# for i in range(1,10):
#     for j in range(1,i+1):
#         # print("*",end="")
#         print(f"{j} x {i} = {i*j}",end="\t")
#     print("")

#打印等腰直角三角形 
for i in range(1,7):
    for j in range(1,i+1):
        print(j,end="")
        # i += 1
    print()