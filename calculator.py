# 这是一个故意包含问题的计算器代码
import random
import os

# 问题1：硬编码的敏感信息 (Security Hotspot)
DB_PASSWORD = "123456"

def unused_function():
    """问题2：未使用的函数 (Code Smell)"""
    x = 100
    y = 200
    z = x + y
    return z

def dangerous_eval(expression):
    """问题3：使用危险的 eval 函数 (Vulnerability)"""
    # 直接执行用户输入的字符串，极其危险
    result = eval(expression)
    return result

def divide_numbers(a, b):
    """问题4：潜在的除零错误 (Bug)"""
    # 没有检查除数是否为零
    result = a / b
    return result

def process_data(data_list):
    """问题5：未使用的变量和可能的空指针 (Code Smell & Bug)"""
    for i in range(len(data_list)):
        item = data_list[i]
        # 问题：如果 data_list 是空的，这里会怎样？
        if item > 10:
            print(f"Item is large: {item}")
    # 问题：变量 'processed' 定义了但从未使用
    processed = True
    return

def main():
    print("简单计算器")
    
    # 调用有问题的方法
    # print(divide_numbers(10, 0))  # 这里注释掉了，但代码本身有隐患
    
    # 演示 eval 风险
    user_input = "__import__('os').system('whoami')"  # 模拟恶意输入
    print("正在执行危险操作...")
    # dangerous_eval(user_input)  # 正式运行时取消注释会执行系统命令
    
    # 调用处理数据的函数
    empty_list = []
    process_data(empty_list)  # 虽然不会崩溃，但逻辑上有隐患

if __name__ == "__main__":
    main()