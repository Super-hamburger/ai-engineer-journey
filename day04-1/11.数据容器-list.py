#列表：
"""
1. 列表的定义方式及特点
列表名 =[元素1，元素2，元素3]
可以存放不同类型元素、可重复、有序、元素可以修改
2.列表的索引
正向索引:从0开始
反向索引：从-1开始
3.列表元素的查看、修改、删除
查看：list1[0]
修改:list1[0] = "A"
删除：del list1[3]
注意：如果指定的索引值超出范围，将会报错
"""


#列表的切片：
"""
1. 列表的切片
语法：s[start:end:step]
特点：
start：开始索引，不指定默认为0（第一个元素的索引）
end：结束索引，不指定默认为列表长度（直到列表末尾）
step：步长，不指定默认为1
"""



#列表的常见方法：
"""
append()        在列表的尾部追加元素        s.append(64)
insert()        在指定的索引之前，插入该元素     s.insert(0，82)
remove()        移除列表中第一个匹配到的值       s.remove(76)
pop()           删除列表中指定索引位置的元素（如果未指定索引，默认删除最后一个）    s.pop()
sort()          对列表进行排序（列表元素的数据类型一致才行）        s.sort()
reverse()       反转列表元素        s.reverse()
"""

# 案例：将用户输入的10个数字，存储到一个列表中，并将列表中的数字进行排序，输出其中的最小值，最大值和平均值
# num_list =[]
# for i in range(10):
#     num = int(input("请输入一个有效数字"))
#     num_list.append(num)

# print("數字列表是：",num_list)

# num_list.sort()
# print("排序后的數字列表是:",num_list)

# print("最小值是：",min(num_list))
# print("最大值是：",max(num_list))
# print("平均值是：",sum(num_list)/len(num_list))


#如何快速合并2個列表
"""
使用+運算符直接合并
使用*進行解包操作(解包指的是將列表這一類數據容器解開成獨立的元素)
"""
# 如何判斷一個元素是否存于列表之中
"""
可以使用in運算符，語法為：元素 in 列表
返回的結果值為布爾值，True表示存在，False表示不存在
"""

list = []
num_list = []
for num in num_list:
    if num not in num_list:
        list.append(num)
