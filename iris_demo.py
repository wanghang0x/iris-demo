import matplotlib.pyplot as plt  # 必备
import pandas as pd
import numpy as np
from fontTools.diff import color
# "更新：增加图片高清设置"
#分支修改标题

# 解决中文显示
plt.rcParams["font.sans-serif"] = ["SimHei"]  # 用黑体显示中文
plt.rcParams["axes.unicode_minus"] = False    # 正常显示负号
# 成绩数据
df = pd.DataFrame({
    "姓名":["张三","李四","王五","赵六"],
    "语文":[85,92,78,88],
    "数学":[90,86,79,80]
})
plt.title("iris_demo")

# 折线图
# plt.plot(df["姓名"], df["语文"], label="语文", color="red", marker="o")
# plt.plot(df["姓名"], df["数学"], label="数学", color="blue", marker="s")
#
# plt.title("成绩对比")
# plt.xlabel("姓名")
# plt.ylabel("分数")
# plt.legend()  # 显示图例
# plt.show()


# 柱状图
# plt.bar(df["姓名"], df["语文"], color="skyblue")
# plt.title("语文成绩")
# plt.show()

# 饼图
# sizes = [25, 35, 20, 20]
# labels = ["一班","二班","三班","四班"]
# plt.pie(sizes, labels=labels, autopct="%1.1f%%")
# plt.show()

# 散点图
# plt.scatter(df["语文"], df["数学"])
# plt.xlabel("语文")
# plt.ylabel("数学")
# plt.show()

# plt.title("标题")    # 标题
# plt.xlabel("X轴名")  # X轴名字
# plt.ylabel("Y轴名")  # Y轴名字
# plt.legend()         # 图例
# plt.show()           # 显示图片（必须写）

# plt.bar(df["姓名"], df["语文"],color="orange")
# plt.title("语文成绩")
# plt.xlabel("学生姓名")
# plt.ylabel("考试分数")
# plt.ylim(0, 100)  # Y轴限定0~100，更贴合考试分值
# plt.show()

# x = np.arange(len(df))  # 生成位置 [0,1,2,3]
# width = 0.35            # 柱子宽度
#
# # 画两个柱子
# plt.bar(x - width/2, df["语文"], width, label="语文", color="skyblue")
# plt.bar(x + width/2, df["数学"], width, label="数学", color="orange")
#
# # 坐标轴 + 标题
# plt.title("语文VS数学成绩对比")
# plt.xlabel("学生")
# plt.ylabel("分数")
# plt.ylim(0, 100)
#
# # 把X轴换回姓名（关键）
# plt.xticks(x, df["姓名"])
#
# # 显示图例
# plt.legend()
# plt.show()