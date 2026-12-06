#模式匹配 math...case
#先计算match指定的表达式的值
#从上到下依次和case后面的值进行匹配
#如果都没有匹配上就执行case_


#基于match...case 实现一个简易的计算器，可以实现+ - */运算，
# 用户输入需要运算的两个数以及运算符之后，就可以进行计算。
# num1 = input("请输入第一个数")
# num2 = input("请输入第二个数")
# oper = input("请输入运算符(+ - * /):")
# match oper:
#     case "+":
#         print(f"num1 + num2 = {num1 + num2}")
#     case "-":
#         print("fnum1 - num2 = {num1 - num2}")
#     case "*":
#         print(f"num1 * num2 = {num1 * num2}")
#     case "/":
#          print(f"num1 / num2 = {num1 / num2}")
#     case _:
#         print("错误")

    


#请你编写一个游戏角色移动控制系统，根据玩家输入的不同指令，控制游戏角色执行相应的动作(输出控制台)。
# 具体规则：
# 玩家输入
# 对应动作
# 上 / w /W
# 角色向上移动
# 角色向下移动
# 下 / s / S
# 角色向左移动
# 左/ a / A
# 右 / d / D
# 角色向右移动
# 跳 / " "(空格)
# 角色跳跃
# 角色发动攻击
# 攻击 / j / J
# 退出 / esc / ESC
# 角色退出游戏

action = input("请输入指令：")
match action:
    case "w"|"W":
        print("角色向前移动")
    case "s"|"S":
        print("角色向后移动")
    case "a"|"A":
        print("角色向左移动")
    case "d"|"D":
        print("角色向右移动")
    case _:
        print("指令错误")