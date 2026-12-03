#------------------------------------------if条件判断-----------------------------------------
score= 700
if score > 680:
    print("欢迎你来清华读书")
    print("也恭喜你即将踏入精彩的大学生活")
print("---------------------------")


score= 500
if score > 680:
    print("欢迎你来清华读书")
    print("也恭喜你即将踏入精彩的大学生活")
print("---------------------------")

# -------------------------------------案例----------------------------------------
# 输入账号密码后登录 B 站
# 需求：结合前面学习的输入输出及 if 条件判断的知识，完成 B 站登录功能的实现（正确账号和密码为 18888888888/666888 ）。
# 1. 提示用户输入账号和密码。
# 2. 判断账号和密码是否正确，如果账号和密码都正确，则登录成功，进入 B 站首页。
# 3. 如果账号和密码有一个错误，则登录失败，提示错误信息。
# if 语句
ok_account = 18888888888
ok_password = 666888
account = int(input("请输入您的B站账号:"))
password = int(input("请输入您的B站密码:"))
if account == ok_account and password == ok_password:
    print("登录成功")
    print("进入B站首页")
if account != ok_account or password != ok_password:
    print("登录失败")
    print("账号或者密码错误")

ok_account = "18888888888"
ok_password = "666888"
account = input("请输入您的B站账号:")
password = input("请输入您的B站密码:")
if account == ok_account and password == ok_password:
    print("登录成功")
    print("进入B站首页")
if account != ok_account or password != ok_password:
    print("登录失败")
    print("账号或者密码错误")


#-------------------------------------------if-else--------------------------------------
# if-else 语句
ok_account = "18888888888"
ok_password = "666888"
account = (input("请输入您的B站账号:"))
password = (input("请输入您的B站密码:"))
if account == ok_account and password == ok_password:
    print("登录成功")
    print("进入B站首页")
else:
    print("登录失败")
    print("账号或者密码错误")

# 1. 需求：根据用户输入的年份，判断这一年是闰年还是平年。
# 非整百年份，且能被 4 整除的年份是闰年
# 整百年份（如 1900 年、2000 年）必须能被 400 整除才是闰年

year = int(input("请输入年份:"))
if (year % 4 == 0 and year %100 != 0) or (year % 400 == 0):
    print(f"{year}是闰年")
else:
    print(f"{year}是平年")

#------------------------------------------练习-------------------------------------
# 1. 根据用户输入的数字，判断该数字是奇数还是偶数

num = int(input("请输入一个数字:"))
if num % 2 == 0:
    print(f"{num}是偶数")
else:
    print(f"{num}是奇数")


# 2. 根据用户输入的年龄，判断该用户是否已经成年（>=18，成年；否则，未成年）

age = int(input("请输入用户年龄:"))
if age >= 18:
    print(f"该用户已成年")
else:
    print(f"该用户未成年")


# 3. 根据用户输入的数字，判断该数字是正数还是负数（不考虑 0）

num = float(input("请输入一个数字:"))
if num > 0:
    print(f"{num}为正数")
else:
    print(f"{num}为负数")


# 4. 根据用户输入的考试分数，判断该分数是否及格了（大于等于 60 就是及格了）

score = int(input("请输入您的分数"))
if score >= 60:
    print(f"{score}您的分数及格了")
else:
    print(f"{score}您的分数不及格")

# -----------------------------------if_elif_else---------------------------------
# 根据用户输入的数字，判断该数字是正数，还是负数，还是 0？
# 如果 数字 > 0 ：正数
# 如果 数字 < 0 ：负数
# 否则：0

num = float(input("请输入一个数字:"))
if num > 0:
    print(f"{num}为正数")
elif num< 0:
    print(f"{num}为负数")
else:
    print(f"{num}既不是正数也不是负数")

#------------------------------------------案例-----------------------------------------
# 案例：根据输入的用户名和密码进行系统登录 -- admin/666888  root/547527  zhangsan/123456

username = input("请输入用户名：")
password = input("请输入密码：")

if username == "admin" and password == "666888":
    print("登录成功1")
elif username == "root" and password == "547527":
    print("登录成功2")
elif username == "zhangsan" and password == "123456":
    print("登录成功3")
else:
    print("登录失败，用户名或密码错误")

#------------------------------------------练习-----------------------------------------
# 1. 根据输入的考试成绩，判断成绩等级。
# 大于等于 85 分为优秀
# 60-85 分为及格
# 否则就是不及格

score = int(input("请输入考试成绩:"))
if score >= 85:
    print("成绩优秀")
elif 60 <= score < 85:
    print("成绩及格")
else:
    print("成绩不及格")


# 2. 购物折扣计算：根据输入的购物车的商品总额，以及如下的折扣规则，计算实际应付的金额。
# 金额 >= 500：8 折
# 300 <= 金额 < 500：9 折
# 100 <= 金额 < 300：95 折
# 金额 < 100：无折扣

amount = float(input("请输入金额:"))
if amount >= 500:
    print("打八折")
    print(f"折扣后应付金额{amount * 0.8}")
elif 300<= amount < 500:
    print("打九折")
    print(f"折扣后应付金额{amount * 0.9}")
elif 100<= amount < 300:
    print("打九五折")
    print(f"折扣后应付金额{amount * 0.95}")
else:
    print("无折扣")
    print(f"折扣后应付金额{amount}")

# 3. 三角形类型判断：根据输入的三个边的边长（正整数），判定是等边三角形、等腰三角形、普通三角形，还是不能构成三角形。
# 构成三角形的条件：两边之和大于第三边
# 三角形判定规则：
#   三个边都相等：等边三角形
#   两个边相等：等腰三角形
#   三个边都不相等：普通三角形

a = int(input("请输入第一个边长:"))
b = int(input("请输入第二个边长:"))
c = int(input("请输入第三个边长:"))
#pass空语句,起到语法占位的作用
if a + b > c and a + c > b and b + c > a:
    if a == b and b == c :
        print(f"{a} {b} {c} 构成等边三角形")
    elif a == b or b == c or a == c:
        print(f"{a} {b} {c} 构成等腰三角形")
    else:
        print(f"{a} {b} {c} 不能构成三角形")
else:
    print(f"{a} {b} {c} 不能构成三角形")

# 4. 北京市居民年度用电电费计算：根据输入的用电度数，计算电费
# 北京市居民电费采用阶梯电价计价方式，所谓阶梯电价是指按照用户消费的电量分段定价，用电价格随用电量增加呈阶梯状逐级递增的一种电价定价机制。
# 阶梯电价规则：
#   第一档：2880 度以下，电费单价 0.4883 元 / 度
#   第二档：2880-4800 度，电费单价 0.5383 元 / 度
#   第三档：4800 度以上，电费单价 0.7883 元 / 度
degree = float(input("请输入您的用电度数:"))
if degree < 2800:
    fee = degree * 0.4883
elif 2880 <= degree <= 4800:
    fee = 2880 * 0.4883 + (degree - 2880) * 0.5383
else:
    fee = 2880 * 0.4883 + (4800 - 2880) * 0.5383 + (degree - 4800) * 0.7883
print(f"您的电费为{fee}")



#------------------------------------------if 字符串-----------------------------------------
# 字符串会自动转化为布尔值, 如果字符串非空, 则为True; 否则为False
s1 = ""
s2 = " " # 有个空格, 会认为有东西
s3 = "ABC"
if s1:
    print("s1为真")
if s2:
    print("s2为真")
if s3:
    print("s3为真")

