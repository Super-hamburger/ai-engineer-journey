# # ------------------#通过type()语句来得到数据的类型，语法：type(数据)。
# #变量本身没有类型，type()中的数据有类型

# print("hello")
# print(type("hello"))  #str

# print(type(10))  #int
# print(type(3.14)) #float
# print(type(True))  #bool
# print(type(False)) #bool
# print(type(None))  #NoneType



# # ---------------------isinstance()语句来判断数据类型，语法：isinstance(数据,类型)
# num = 10
# print(isinstance(num,int))  #True  1
# print(isinstance(num,float))  #False  0
# print(isinstance(num,bool))  #False  0


# 字符串的定义方式：
# 单引号(' ')、双引号(" ")、三引号(''' '''或""" """)，三引号可以换行
# 常见的转义字符：
# \n 换行 ---- \t 制表符 ---- \\ 反斜杠 ---- \' 单引号 ---- \" 双引号 ---- 

#字符串的拼接 特殊情况str() + int() 需要将int()转换为str()，否则会报错，str(int)
            #  格式化 %s  或者  f“{变量}”
