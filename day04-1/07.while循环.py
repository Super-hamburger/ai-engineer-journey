# i = 0
# while i<10:
#     print("Hello ")
#     i += 1
# else:
#     print("循环正常结束")


#while循环注意事项：
""""条件表达式的结果必须为布尔类型
通过空格缩进表述层级关系
规划好终止的条件，避免陷入死循环
else是正常跳出循环
"""

#while案例：计算1-100以内所有偶数的和
total = 0
i = 1
while i<=100:
    if(i%2==0):
        total += i
    i += 1
print(total)