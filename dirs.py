import os

# 项目根目录
# 获取当前dirs.py文件所在的目录作为项目根目录
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))


# 要创建的目录列表
dirs = [
    "project_code",     # 代码目录
    "result",           # 结果目录
    "result/figures",   # 图片目录
    "notebooks",        # Jupyter笔记本目录
]

# 逐个创建目录
for d in dirs:
    full_path = os.path.join(PROJECT_ROOT, d)
    os.makedirs(full_path,exist_ok=True)
    print(f"创建目录:{full_path}")

print("\n目录结构创建完成")
print("请将数据文件放入data/目录,代码放入project_code/目录")