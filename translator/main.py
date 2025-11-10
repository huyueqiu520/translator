import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
from translator import Translator

class TranslatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("多语言翻译器 - 支持中英日韩互译")
        self.root.geometry("900x700")
        self.root.minsize(800, 600)
        
        # 设置样式
        self.setup_styles()
        
        # 创建翻译器实例
        self.translator = Translator()
        
        # 创建界面元素
        self.create_widgets()
        
    def setup_styles(self):
        # 设置主题样式
        style = ttk.Style()
        style.theme_use('clam')  # 使用现代化主题
        
    def create_widgets(self):
        # 主框架
        main_frame = ttk.Frame(self.root, padding="15")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 标题
        title_label = ttk.Label(main_frame, text="多语言翻译器", font=("微软雅黑", 18, "bold"))
        title_label.pack(pady=(0, 15))
        
        # 语言选择区域
        lang_frame = ttk.LabelFrame(main_frame, text="语言设置", padding="10")
        lang_frame.pack(fill=tk.X, pady=(0, 15))
        
        # 语言选择子框架
        lang_select_frame = ttk.Frame(lang_frame)
        lang_select_frame.pack(fill=tk.X)
        
        ttk.Label(lang_select_frame, text="源语言:", font=("微软雅黑", 10)).pack(side=tk.LEFT, padx=(0, 10))
        self.source_lang = ttk.Combobox(lang_select_frame, values=["自动检测", "中文", "英文", "日文", "韩文"], state="readonly", width=12, font=("微软雅黑", 10))
        self.source_lang.pack(side=tk.LEFT, padx=(0, 30))
        self.source_lang.set("自动检测")
        
        ttk.Label(lang_select_frame, text="目标语言:", font=("微软雅黑", 10)).pack(side=tk.LEFT, padx=(0, 10))
        self.target_lang = ttk.Combobox(lang_select_frame, values=["中文", "英文", "日文", "韩文"], state="readonly", width=12, font=("微软雅黑", 10))
        self.target_lang.pack(side=tk.LEFT)
        self.target_lang.set("英文")
        
        # 交换语言按钮
        swap_btn = ttk.Button(lang_select_frame, text="⇄", width=3, command=self.swap_languages)
        swap_btn.pack(side=tk.LEFT, padx=(10, 0))
        
        # 主体内容框架
        content_frame = ttk.Frame(main_frame)
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # 输入区域
        input_frame = ttk.LabelFrame(content_frame, text="输入文本", padding="10")
        input_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        self.input_text = scrolledtext.ScrolledText(input_frame, height=15, font=("微软雅黑", 11), wrap=tk.WORD)
        self.input_text.pack(fill=tk.BOTH, expand=True)
        
        # 输出区域
        output_frame = ttk.LabelFrame(content_frame, text="翻译结果", padding="10")
        output_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        self.output_text = scrolledtext.ScrolledText(output_frame, height=15, font=("微软雅黑", 11), wrap=tk.WORD, state=tk.DISABLED)
        self.output_text.pack(fill=tk.BOTH, expand=True)
        
        # 按钮区域
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(15, 0))
        
        # 按钮子框架
        btn_sub_frame = ttk.Frame(button_frame)
        btn_sub_frame.pack()
        
        self.translate_btn = ttk.Button(btn_sub_frame, text="翻译 (Ctrl+Enter)", command=self.translate_text)
        self.translate_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.clear_btn = ttk.Button(btn_sub_frame, text="清空", command=self.clear_text)
        self.clear_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.copy_btn = ttk.Button(btn_sub_frame, text="复制结果", command=self.copy_result)
        self.copy_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # 绑定快捷键
        self.root.bind('<Control-Return>', lambda e: self.translate_text())
        self.root.bind('<Control-KeyPress>', self.handle_ctrl_shortcuts)
        
        # 状态栏
        self.status_var = tk.StringVar()
        self.status_var.set("就绪")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.pack(fill=tk.X, pady=(10, 0))
    
    def handle_ctrl_shortcuts(self, event):
        # 处理Ctrl+A全选等快捷键
        if event.keysym == 'a':
            if self.root.focus_get() == self.input_text:
                self.input_text.tag_add(tk.SEL, "1.0", tk.END)
                return "break"
    
    def swap_languages(self):
        """交换源语言和目标语言"""
        source = self.source_lang.get()
        target = self.target_lang.get()
        
        # 如果源语言是自动检测，则不能作为目标语言
        if source == "自动检测":
            messagebox.showinfo("提示", "源语言为自动检测时无法交换")
            return
            
        self.source_lang.set(target)
        self.target_lang.set(source)
    
    def translate_text(self):
        input_text = self.input_text.get("1.0", tk.END).strip()
        if not input_text:
            messagebox.showwarning("警告", "请输入要翻译的文本")
            return
        
        source_lang = self.source_lang.get()
        target_lang = self.target_lang.get()
        
        # 检查是否选择了相同的语言
        if source_lang == target_lang and source_lang != "自动检测":
            messagebox.showwarning("警告", "源语言和目标语言不能相同")
            return
        
        # 映射语言名称到代码
        lang_map = {
            "中文": "zh-CN",
            "英文": "en",
            "日文": "ja",
            "韩文": "ko",
            "自动检测": "autodetect"  # 使用"autodetect"表示自动检测
        }
        
        source_code = lang_map.get(source_lang, "autodetect")
        target_code = lang_map.get(target_lang, "en")
        
        # 更新状态
        self.status_var.set("正在翻译...")
        self.translate_btn.config(state=tk.DISABLED)
        self.root.update()
        
        try:
            result = self.translator.translate(input_text, source_code, target_code)
            self.output_text.config(state=tk.NORMAL)
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert("1.0", result)
            self.output_text.config(state=tk.DISABLED)
            self.status_var.set("翻译完成")
        except Exception as e:
            self.output_text.config(state=tk.NORMAL)
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert("1.0", f"翻译出错: {str(e)}")
            self.output_text.config(state=tk.DISABLED)
            self.status_var.set("翻译失败")
            messagebox.showerror("错误", f"翻译出错: {str(e)}")
        finally:
            self.translate_btn.config(state=tk.NORMAL)
    
    def clear_text(self):
        self.input_text.delete("1.0", tk.END)
        self.output_text.config(state=tk.NORMAL)
        self.output_text.delete("1.0", tk.END)
        self.output_text.config(state=tk.DISABLED)
        self.status_var.set("已清空")
    
    def copy_result(self):
        result_text = self.output_text.get("1.0", tk.END).strip()
        if result_text:
            self.root.clipboard_clear()
            self.root.clipboard_append(result_text)
            self.status_var.set("结果已复制到剪贴板")
            messagebox.showinfo("提示", "翻译结果已复制到剪贴板")
        else:
            messagebox.showinfo("提示", "没有可复制的内容")

if __name__ == "__main__":
    root = tk.Tk()
    app = TranslatorApp(root)
    root.mainloop()