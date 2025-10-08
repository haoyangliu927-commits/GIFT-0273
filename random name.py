import random

def select_random_name(filename="name_list.txt"):
    try:
        # 'r' 只读模式，使用 with 语句确保文件自动关闭
        with open(filename, 'r', encoding='utf-8') as f:
            # 读取所有行，并去除每行末尾的换行符和空格
            names = [line.strip() for line in f]
    except FileNotFoundError:
        # 如果文件不存在，立即打印错误并退出
        print(f"错误：文件 '{filename}' 不存在。")
        return
    # 从列表中随机选择一个姓名
    # 如果文件存在但为空，这里会抛出 IndexError，由 Python 默认处理
    selected_name = random.choice(names)
    # 打印结果
    print(f" {selected_name} ")

# 调用函数开始执行
if __name__ == "__main__":
    select_random_name()