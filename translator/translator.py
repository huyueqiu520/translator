import requests
import json
import time

class Translator:
    def __init__(self):
        # 使用免费的翻译API服务
        self.api_url = "https://api.mymemory.translated.net/get"
    
    def translate(self, text, source_lang, target_lang):
        """
        翻译文本
        :param text: 要翻译的文本
        :param source_lang: 源语言代码
        :param target_lang: 目标语言代码
        :return: 翻译结果
        """
        if not text.strip():
            return ""
        
        # 如果源语言是"autodetect"，使用自定义语言检测
        if source_lang == "autodetect" or source_lang == "auto":
            # 对于中文、英文、日文、韩文，我们使用一些简单的启发式方法来检测
            detected_lang = self._detect_language(text)
            source_lang = detected_lang
        
        # 使用MyMemory API进行翻译
        return self._translate_with_mymemory(text, source_lang, target_lang)
    
    def _detect_language(self, text):
        """
        简单的语言检测
        :param text: 要检测的文本
        :return: 检测到的语言代码
        """
        text = text.strip()[:100]  # 只检查前100个字符以提高性能
        
        # 检测中文（包含中文字符）
        chinese_chars = 0
        for char in text:
            if '\u4e00' <= char <= '\u9fff':
                chinese_chars += 1
        
        if len(text) > 0 and chinese_chars / len(text) > 0.3:  # 如果超过30%的字符是中文
            return "zh-CN"
        
        # 检测日文（包含平假名或片假名）
        japanese_chars = 0
        for char in text:
            if ('\u3040' <= char <= '\u309f') or ('\u30a0' <= char <= '\u30ff'):
                japanese_chars += 1
        
        if len(text) > 0 and japanese_chars / len(text) > 0.1:  # 如果超过10%的字符是日文
            return "ja"
        
        # 检测韩文
        korean_chars = 0
        for char in text:
            if '\uac00' <= char <= '\ud7af':
                korean_chars += 1
        
        if len(text) > 0 and korean_chars / len(text) > 0.1:  # 如果超过10%的字符是韩文
            return "ko"
        
        # 默认返回英文
        return "en"
    
    def _translate_with_mymemory(self, text, source_lang, target_lang):
        """
        使用MyMemory翻译API
        """
        # 正常的语言对格式是: 源语言|目标语言
        langpair = f'{source_lang}|{target_lang}'
        
        params = {
            'q': text,
            'langpair': langpair,
        }
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        try:
            # 添加verify=False来忽略SSL证书验证问题（仅用于测试环境）
            # 在生产环境中，应该正确配置SSL证书
            import urllib3
            urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
            
            response = requests.get(self.api_url, params=params, headers=headers, timeout=15, verify=False)
            response.raise_for_status()
            result = response.json()
            
            if result.get('responseStatus') == 200:
                translated_text = result['responseData']['translatedText']
                # 处理可能的错误响应
                if translated_text and not translated_text.startswith("翻译失败") and not translated_text.startswith("翻译服务异常"):
                    return translated_text
                else:
                    return f"翻译失败: 服务返回异常结果"
            else:
                return f"翻译失败: {result.get('responseDetails', '未知错误')}"
        except requests.exceptions.SSLError as e:
            return f"SSL连接错误: {str(e)}"
        except requests.exceptions.ConnectionError as e:
            return f"连接错误: {str(e)}"
        except requests.exceptions.Timeout as e:
            return f"请求超时: {str(e)}"
        except Exception as e:
            return f"翻译服务异常: {str(e)}"