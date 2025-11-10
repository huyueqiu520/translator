# 测试自动检测功能
from translator import Translator

def test_auto_detect():
    translator = Translator()
    
    print("=== 测试自动检测功能 ===")
    
    # 测试自动检测中文并翻译成英文
    print("\n1. 测试自动检测中文并翻译成英文:")
    result = translator.translate("你好世界", "autodetect", "en")  # 使用"autodetect"表示自动检测
    print(f"输入: 你好世界")
    print(f"输出: {result}")
    
    # 测试自动检测英文并翻译成中文
    print("\n2. 测试自动检测英文并翻译成中文:")
    result = translator.translate("Hello World", "autodetect", "zh-CN")
    print(f"输入: Hello World")
    print(f"输出: {result}")
    
    # 测试自动检测英文并翻译成日文
    print("\n3. 测试自动检测英文并翻译成日文:")
    result = translator.translate("Good morning", "autodetect", "ja")
    print(f"输入: Good morning")
    print(f"输出: {result}")
    
    # 测试自动检测日文并翻译成中文
    print("\n4. 测试自动检测日文并翻译成中文:")
    result = translator.translate("こんにちは", "autodetect", "zh-CN")
    print(f"输入: こんにちは")
    print(f"输出: {result}")
    
    print("\n=== 自动检测功能测试完成 ===")

if __name__ == "__main__":
    test_auto_detect()