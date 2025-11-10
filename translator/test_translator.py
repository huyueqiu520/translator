# 翻译器功能测试脚本
from translator import Translator

def test_translation():
    translator = Translator()
    
    print("=== 翻译器功能测试 ===")
    
    # 测试中文翻译成英文
    print("\n1. 测试中文翻译成英文:")
    result = translator.translate("你好世界", "zh-CN", "en")
    print(f"输入: 你好世界")
    print(f"输出: {result}")
    
    # 测试英文翻译成中文
    print("\n2. 测试英文翻译成中文:")
    result = translator.translate("Hello World", "en", "zh-CN")
    print(f"输入: Hello World")
    print(f"输出: {result}")
    
    # 测试英文翻译成日文
    print("\n3. 测试英文翻译成日文:")
    result = translator.translate("Good morning", "en", "ja")
    print(f"输入: Good morning")
    print(f"输出: {result}")
    
    # 测试日文翻译成中文
    print("\n4. 测试日文翻译成中文:")
    result = translator.translate("こんにちは", "ja", "zh-CN")
    print(f"输入: こんにちは")
    print(f"输出: {result}")
    
    # 测试韩文翻译成中文
    print("\n5. 测试韩文翻译成中文:")
    result = translator.translate("안녕하세요", "ko", "zh-CN")
    print(f"输入: 안녕하세요")
    print(f"输出: {result}")
    
    print("\n=== 测试完成 ===")

if __name__ == "__main__":
    test_translation()