import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
import os
import sys
import io
from contextlib import redirect_stdout

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from you_get import common as you_get

# 语言配置
LANGUAGES = {
    'en': {
        'title': 'YouGet Downloader - Sci-Fi Edition',
        'header': '◆ YOUGET DOWNLOADER ◆',
        'url_label': 'VIDEO URL:',
        'path_label': 'SAVE PATH:',
        'merge_check': 'MERGE VIDEO STREAMS',
        'download_btn': '▸ START DOWNLOAD',
        'downloading_btn': '▸ DOWNLOADING...',
        'status_ready': 'STATUS: READY',
        'status_downloading': 'STATUS: DOWNLOADING...',
        'error_url': 'Please enter a video URL',
        'error_title': 'Error',
        'error_download_title': 'Download Error',
        'log_start': 'Starting download...',
        'log_url': 'URL:',
        'log_output': 'Output:',
        'log_merge': 'Merge:',
        'log_quality': 'Quality:',
        'log_complete': 'Download completed!',
        'log_error': 'Error:',
        'quality_btn': 'SELECT QUALITY',
        'quality_title': 'Select Quality',
        'quality_error': 'No quality options available',
        'quality_loading': 'Loading quality options...',
        'timeout_label': 'TIMEOUT (sec):',
        'player_label': 'PLAYER:',
        'cookies_label': 'COOKIES:'
    },
    'zh': {
        'title': 'YouGet 下载器 - 科幻版',
        'header': '◆ YOU-GET 下载器 ◆',
        'url_label': '视频地址:',
        'path_label': '保存路径:',
        'merge_check': '合并视频流',
        'download_btn': '▸ 开始下载',
        'downloading_btn': '▸ 下载中...',
        'status_ready': '状态: 就绪',
        'status_downloading': '状态: 下载中...',
        'error_url': '请输入视频地址',
        'error_title': '错误',
        'error_download_title': '下载错误',
        'log_start': '开始下载...',
        'log_url': '地址:',
        'log_output': '输出:',
        'log_merge': '合并:',
        'log_quality': '画质:',
        'log_complete': '下载完成!',
        'log_error': '错误:',
        'quality_btn': '选择清晰度',
        'quality_title': '选择清晰度',
        'quality_error': '无可用清晰度选项',
        'quality_loading': '正在加载清晰度选项...',
        'timeout_label': '超时 (秒):',
        'player_label': '播放器:',
        'cookies_label': 'Cookies:'
    }
}


class SciFiDownloader(tk.Tk):
    def __init__(self):
        super().__init__()

        self.current_language = 'en'
        self.lang = LANGUAGES[self.current_language]

        self.title(self.lang['title'])
        self.geometry("800x700")
        self.resizable(False, False)

        # 下载参数
        self.stream_id = None
        self.timeout = 600
        self.player = None
        self.cookies = None

        self._setup_styles()
        self._create_widgets()
        self._apply_scifi_theme()

        self.download_thread = None
        self.is_downloading = False

    def _setup_styles(self):
        """配置科幻风格样式"""
        self.style = ttk.Style(self)
        self.style.theme_use('clam')

        self.style.configure('SciFi.TFrame', background='#0a0e17')
        self.style.configure('SciFiLabel.TLabel',
                            background='#0a0e17',
                            foreground='#00d4ff',
                            font=('Consolas', 10))
        self.style.configure('SciFiEntry.TEntry',
                            fieldbackground='#1a1f2e',
                            background='#1a1f2e',
                            foreground='#00d4ff',
                            bordercolor='#00d4ff',
                            lightcolor='#00d4ff',
                            darkcolor='#00d4ff',
                            font=('Consolas', 11))
        self.style.configure('SciFiButton.TButton',
                            background='#0d4f5c',
                            foreground='#00d4ff',
                            bordercolor='#00d4ff',
                            lightcolor='#0d4f5c',
                            darkcolor='#0a0e17',
                            font=('Consolas', 11, 'bold'))
        self.style.map('SciFiButton.TButton',
                      background=[('active', '#00d4ff'), ('pressed', '#008ba3')],
                      foreground=[('active', '#0a0e17'), ('pressed', '#0a0e17')])
        self.style.configure('SciFiCheck.TCheckbutton',
                            background='#0a0e17',
                            foreground='#00d4ff',
                            font=('Consolas', 10))
        self.style.configure('SciFiProgress.Horizontal.TProgressbar',
                            background='#00d4ff',
                            troughcolor='#1a1f2e',
                            bordercolor='#00d4ff',
                            lightcolor='#00d4ff',
                            darkcolor='#00d4ff')

    def _create_widgets(self):
        """创建GUI组件"""
        main_frame = ttk.Frame(self, style='SciFi.TFrame', padding=30)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # 顶部标题和语言切换
        header_frame = ttk.Frame(main_frame, style='SciFi.TFrame')
        header_frame.pack(fill=tk.X, pady=(0, 30))
        
        title_label = tk.Label(
            header_frame,
            text=self.lang['header'],
            font=('Consolas', 18, 'bold'),
            background='#0a0e17',
            foreground='#00d4ff'
        )
        title_label.pack(side=tk.LEFT)
        
        lang_btn = tk.Button(
            header_frame,
            text="EN / 中文",
            font=('Consolas', 9, 'bold'),
            background='#0d4f5c',
            foreground='#00d4ff',
            activebackground='#00d4ff',
            activeforeground='#0a0e17',
            relief=tk.FLAT,
            bd=0,
            padx=15,
            pady=5,
            command=self._toggle_language
        )
        lang_btn.pack(side=tk.RIGHT)

        url_frame = ttk.Frame(main_frame, style='SciFi.TFrame')
        url_frame.pack(fill=tk.X, pady=10)
        tk.Label(
            url_frame,
            text=self.lang['url_label'],
            font=('Consolas', 10, 'bold'),
            background='#0a0e17',
            foreground='#00d4ff'
        ).pack(side=tk.LEFT, padx=(0, 10))

        self.url_entry = tk.Entry(
            url_frame,
            font=('Consolas', 11),
            background='#1a1f2e',
            foreground='#00d4ff',
            insertbackground='#00d4ff',
            relief=tk.FLAT,
            bd=5,
            highlightthickness=2,
            highlightcolor='#00d4ff',
            highlightbackground='#1a1f2e'
        )
        self.url_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)

        path_frame = ttk.Frame(main_frame, style='SciFi.TFrame')
        path_frame.pack(fill=tk.X, pady=10)
        tk.Label(
            path_frame,
            text=self.lang['path_label'],
            font=('Consolas', 10, 'bold'),
            background='#0a0e17',
            foreground='#00d4ff'
        ).pack(side=tk.LEFT, padx=(0, 10))

        self.path_entry = tk.Entry(
            path_frame,
            font=('Consolas', 11),
            background='#1a1f2e',
            foreground='#00d4ff',
            insertbackground='#00d4ff',
            relief=tk.FLAT,
            bd=5,
            highlightthickness=2,
            highlightcolor='#00d4ff',
            highlightbackground='#1a1f2e'
        )
        self.path_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)

        browse_btn = tk.Button(
            path_frame,
            text="◇",
            font=('Consolas', 12, 'bold'),
            background='#0d4f5c',
            foreground='#00d4ff',
            activebackground='#00d4ff',
            activeforeground='#0a0e17',
            relief=tk.FLAT,
            bd=0,
            padx=10,
            pady=2,
            command=self._browse_folder
        )
        browse_btn.pack(side=tk.RIGHT, padx=(10, 0))

        # 合并和超时设置在同一行
        merge_timeout_frame = ttk.Frame(main_frame, style='SciFi.TFrame')
        merge_timeout_frame.pack(fill=tk.X, pady=10)
        
        # 合并选项
        self.merge_var = tk.BooleanVar(value=True)
        merge_check = tk.Checkbutton(
            merge_timeout_frame,
            text=self.lang['merge_check'],
            variable=self.merge_var,
            font=('Consolas', 10, 'bold'),
            background='#0a0e17',
            foreground='#00d4ff',
            selectcolor='#1a1f2e',
            activebackground='#0a0e17',
            activeforeground='#00d4ff'
        )
        merge_check.pack(side=tk.LEFT, padx=(0, 20))
        
        # 超时设置
        timeout_frame = ttk.Frame(merge_timeout_frame, style='SciFi.TFrame')
        timeout_frame.pack(side=tk.LEFT)
        self.timeout_label = tk.Label(
            timeout_frame,
            text=self.lang['timeout_label'],
            font=('Consolas', 9, 'bold'),
            background='#0a0e17',
            foreground='#00d4ff'
        )
        self.timeout_label.pack(side=tk.LEFT, padx=(0, 5))
        self.timeout_var = tk.StringVar(value='600')
        timeout_entry = tk.Entry(
            timeout_frame,
            textvariable=self.timeout_var,
            font=('Consolas', 9),
            background='#1a1f2e',
            foreground='#00d4ff',
            insertbackground='#00d4ff',
            relief=tk.FLAT,
            bd=3,
            width=10,
            justify=tk.CENTER
        )
        timeout_entry.pack(side=tk.LEFT)

        # 清晰度选择区域
        quality_frame = ttk.Frame(main_frame, style='SciFi.TFrame')
        quality_frame.pack(fill=tk.X, pady=10)
        
        quality_btn = tk.Button(
            quality_frame,
            text=self.lang['quality_btn'],
            font=('Consolas', 10, 'bold'),
            background='#0d4f5c',
            foreground='#00d4ff',
            activebackground='#00d4ff',
            activeforeground='#0a0e17',
            relief=tk.FLAT,
            bd=0,
            padx=20,
            pady=8,
            command=self._select_quality
        )
        quality_btn.pack(side=tk.LEFT)
        
        # 清晰度显示标签
        self.quality_label = tk.Label(
            quality_frame,
            text="-",
            font=('Consolas', 9),
            background='#1a1f2e',
            foreground='#00ffcc',
            relief=tk.FLAT,
            bd=3,
            padx=10
        )
        self.quality_label.pack(side=tk.LEFT, padx=(10, 0), fill=tk.X, expand=True)

        # 播放器和Cookies设置
        player_cookies_frame = ttk.Frame(main_frame, style='SciFi.TFrame')
        player_cookies_frame.pack(fill=tk.X, pady=10)
        
        # 播放器设置
        player_frame = ttk.Frame(player_cookies_frame, style='SciFi.TFrame')
        player_frame.pack(fill=tk.X, pady=5)
        self.player_label = tk.Label(
            player_frame,
            text=self.lang['player_label'],
            font=('Consolas', 9, 'bold'),
            background='#0a0e17',
            foreground='#00d4ff'
        )
        self.player_label.pack(side=tk.LEFT, padx=(0, 10))
        self.player_var = tk.StringVar(value='')
        player_entry = tk.Entry(
            player_frame,
            textvariable=self.player_var,
            font=('Consolas', 9),
            background='#1a1f2e',
            foreground='#00d4ff',
            insertbackground='#00d4ff',
            relief=tk.FLAT,
            bd=3
        )
        player_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)

        # Cookies 设置
        cookies_frame = ttk.Frame(player_cookies_frame, style='SciFi.TFrame')
        cookies_frame.pack(fill=tk.X, pady=5)
        self.cookies_label = tk.Label(
            cookies_frame,
            text=self.lang['cookies_label'],
            font=('Consolas', 9, 'bold'),
            background='#0a0e17',
            foreground='#00d4ff'
        )
        self.cookies_label.pack(side=tk.LEFT, padx=(0, 10))
        self.cookies_var = tk.StringVar(value='')
        cookies_entry = tk.Entry(
            cookies_frame,
            textvariable=self.cookies_var,
            font=('Consolas', 9),
            background='#1a1f2e',
            foreground='#00d4ff',
            insertbackground='#00d4ff',
            relief=tk.FLAT,
            bd=3
        )
        cookies_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        # Cookies 文件选择按钮
        cookies_browse_btn = tk.Button(
            cookies_frame,
            text="◇",
            font=('Consolas', 12, 'bold'),
            background='#0d4f5c',
            foreground='#00d4ff',
            activebackground='#00d4ff',
            activeforeground='#0a0e17',
            relief=tk.FLAT,
            bd=0,
            padx=10,
            pady=2,
            command=self._browse_cookies
        )
        cookies_browse_btn.pack(side=tk.RIGHT, padx=(10, 0))

        self.download_btn = tk.Button(
            main_frame,
            text=self.lang['download_btn'],
            font=('Consolas', 11, 'bold'),
            background='#0d4f5c',
            foreground='#00d4ff',
            activebackground='#00d4ff',
            activeforeground='#0a0e17',
            relief=tk.FLAT,
            bd=0,
            padx=25,
            pady=8,
            command=self._start_download
        )
        self.download_btn.pack(pady=15)

        self.progress_label = tk.Label(
            main_frame,
            text=self.lang['status_ready'],
            font=('Consolas', 10),
            background='#0a0e17',
            foreground='#00ffcc'
        )
        self.progress_label.pack(pady=5)

        self.progress_bar = ttk.Progressbar(
            main_frame,
            style='SciFiProgress.Horizontal.TProgressbar',
            length=600,
            mode='indeterminate'
        )
        self.progress_bar.pack(pady=10)

        # 日志区域 - 增大高度
        log_frame = ttk.Frame(main_frame, style='SciFi.TFrame')
        log_frame.pack(fill=tk.BOTH, expand=True, pady=(10, 0))
        
        self.log_text = tk.Text(
            log_frame,
            font=('Consolas', 9),
            background='#0d1117',
            foreground='#00d4ff',
            relief=tk.FLAT,
            bd=10,
            state='disabled'
        )
        self.log_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # 美化滚动条
        scrollbar = ttk.Scrollbar(log_frame, orient='vertical', command=self.log_text.yview)
        scrollbar.pack(side=tk.RIGHT, fill='y')
        self.log_text.config(yscrollcommand=scrollbar.set)
        
        # 存储引用
        self.title_label = title_label
        self.url_label = url_frame.winfo_children()[0]
        self.path_label = path_frame.winfo_children()[0]
        self.merge_check = merge_check
        self.quality_btn = quality_btn
        self.quality_label = self.quality_label
        self.lang_btn = lang_btn

    def _apply_scifi_theme(self):
        """应用科幻主题配置"""
        self.configure(bg='#0a0e17')

    def _toggle_language(self):
        """切换语言"""
        self.current_language = 'zh' if self.current_language == 'en' else 'en'
        self.lang = LANGUAGES[self.current_language]
        
        # 更新UI文本
        self.title(self.lang['title'])
        self.title_label.config(text=self.lang['header'])
        self.url_label.config(text=self.lang['url_label'])
        self.path_label.config(text=self.lang['path_label'])
        self.merge_check.config(text=self.lang['merge_check'])
        
        if hasattr(self, 'quality_btn'):
            self.quality_btn.config(text=self.lang['quality_btn'])
        if hasattr(self, 'timeout_label'):
            self.timeout_label.config(text=self.lang['timeout_label'])
        if hasattr(self, 'player_label'):
            self.player_label.config(text=self.lang['player_label'])
        if hasattr(self, 'cookies_label'):
            self.cookies_label.config(text=self.lang['cookies_label'])
        
        if not self.is_downloading:
            self.download_btn.config(text=self.lang['download_btn'])
        self.progress_label.config(text=self.lang['status_ready'])

    def _select_quality(self):
        """选择清晰度"""
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showerror(self.lang['error_title'], self.lang['error_url'])
            return

        # 创建加载窗口
        loading_window = tk.Toplevel(self)
        loading_window.title(self.lang['quality_title'])
        loading_window.geometry("300x100")
        loading_window.resizable(False, False)
        loading_window.configure(bg='#0a0e17')
        loading_window.transient(self)
        loading_window.grab_set()

        loading_label = tk.Label(
            loading_window,
            text=self.lang['quality_loading'],
            font=('Consolas', 10),
            background='#0a0e17',
            foreground='#00d4ff'
        )
        loading_label.pack(pady=30)

        # 在后台线程中获取清晰度选项
        def get_quality_options():
            try:
                # 导入需要的模块
                from you_get import common as you_get
                import io
                import sys
                
                old_stdout = sys.stdout
                sys.stdout = io.StringIO()
                
                # 获取cookies
                cookies = self.cookies_var.get().strip() or None
                
                # 使用info_only参数获取信息，同时传递cookies
                kwargs = {'info_only': True}
                if cookies:
                    kwargs['cookies'] = cookies
                
                you_get.any_download(url, **kwargs)
                
                output = sys.stdout.getvalue()
                sys.stdout = old_stdout
                
                # 解析输出，提取清晰度选项
                quality_options = []
                lines = output.split('\n')
                for line in lines:
                    if 'itag:' in line or 'format:' in line:
                        # 提取清晰度信息
                        parts = line.strip().split(' ')
                        if parts:
                            quality = parts[-1].strip()
                            quality_options.append(quality)
                
                return quality_options
            except Exception as e:
                return []

        def show_quality_dialog():
            quality_options = get_quality_options()
            loading_window.destroy()
            
            if not quality_options:
                messagebox.showerror(self.lang['error_title'], self.lang['quality_error'])
                return

            # 创建清晰度选择窗口
            quality_window = tk.Toplevel(self)
            quality_window.title(self.lang['quality_title'])
            quality_window.geometry("400x300")
            quality_window.resizable(False, False)
            quality_window.configure(bg='#0a0e17')
            quality_window.transient(self)
            quality_window.grab_set()

            # 创建滚动列表
            frame = ttk.Frame(quality_window, style='SciFi.TFrame')
            frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

            listbox = tk.Listbox(
                frame,
                font=('Consolas', 10),
                background='#1a1f2e',
                foreground='#00d4ff',
                selectbackground='#0d4f5c',
                selectforeground='#00d4ff',
                relief=tk.FLAT,
                bd=2,
                highlightthickness=2,
                highlightcolor='#00d4ff',
                highlightbackground='#1a1f2e'
            )
            listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

            scrollbar = ttk.Scrollbar(frame, orient='vertical', command=listbox.yview)
            scrollbar.pack(side=tk.RIGHT, fill='y')
            listbox.config(yscrollcommand=scrollbar.set)

            # 添加清晰度选项
            for quality in quality_options:
                listbox.insert(tk.END, quality)

            # 默认选择第一个
            if quality_options:
                listbox.select_set(0)

            def select_quality():
                selected = listbox.curselection()
                if selected:
                    self.stream_id = quality_options[selected[0]]
                    # 更新清晰度显示标签
                    self.quality_label.config(text=self.stream_id)
                    quality_window.destroy()

            # 确定按钮
            btn_frame = ttk.Frame(quality_window, style='SciFi.TFrame')
            btn_frame.pack(fill=tk.X, padx=20, pady=(0, 20))

            select_btn = tk.Button(
                btn_frame,
                text="SELECT",
                font=('Consolas', 10, 'bold'),
                background='#0d4f5c',
                foreground='#00d4ff',
                activebackground='#00d4ff',
                activeforeground='#0a0e17',
                relief=tk.FLAT,
                bd=0,
                padx=20,
                pady=8,
                command=select_quality
            )
            select_btn.pack(pady=10)

        # 在后台线程中执行
        threading.Thread(target=show_quality_dialog, daemon=True).start()

    def _browse_folder(self):
        """选择下载目录"""
        folder = filedialog.askdirectory(initialdir=os.path.expanduser("~"))
        if folder:
            self.path_entry.delete(0, tk.END)
            self.path_entry.insert(0, folder)

    def _browse_cookies(self):
        """选择cookies文件"""
        file = filedialog.askopenfilename(
            initialdir=os.path.expanduser("~"),
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if file:
            self.cookies_var.set(file)

    def _log(self, message):
        """在日志文本框中添加消息"""
        def append():
            self.log_text.config(state='normal')
            self.log_text.insert(tk.END, message + '\n')
            self.log_text.see(tk.END)
            self.log_text.config(state='disabled')
        self.after(0, append)

    def _start_download(self):
        """开始下载"""
        if self.is_downloading:
            return

        url = self.url_entry.get().strip()
        if not url:
            messagebox.showerror(self.lang['error_title'], self.lang['error_url'])
            return

        output_dir = self.path_entry.get().strip() or "output"
        merge = self.merge_var.get()
        
        # 获取高级参数
        try:
            timeout = int(self.timeout_var.get())
        except ValueError:
            timeout = 600
        player = self.player_var.get().strip() or None
        cookies = self.cookies_var.get().strip() or None

        self.is_downloading = True
        self.download_btn.config(state='disabled', text=self.lang['downloading_btn'])
        self.progress_bar.start(10)
        self.progress_label.config(text=self.lang['status_downloading'], foreground='#ffcc00')
        
        log_message = f"{self.lang['log_start']}\n"
        log_message += f"{self.lang['log_url']}: {url}\n"
        log_message += f"{self.lang['log_output']}: {output_dir}\n"
        log_message += f"{self.lang['log_merge']}: {merge}\n"
        if self.stream_id:
            log_message += f"{self.lang['log_quality']}: {self.stream_id}\n"
        log_message += f"{'-'*50}"
        self._log(log_message)

        self.download_thread = threading.Thread(
            target=self._download_worker,
            args=(url, output_dir, merge, self.stream_id, timeout, player, cookies),
            daemon=True
        )
        self.download_thread.start()

    def _download_worker(self, url, output_dir, merge, stream_id=None, timeout=600, player=None, cookies=None):
        """后台下载工作线程"""
        try:
            old_stdout = sys.stdout
            sys.stdout = io.StringIO()

            # 构建参数字典
            kwargs = {
                'output_dir': output_dir,
                'merge': merge
            }
            
            if stream_id:
                kwargs['stream_id'] = stream_id
            if timeout:
                kwargs['timeout'] = timeout
            if player:
                kwargs['player'] = player
            if cookies:
                kwargs['cookies'] = cookies

            you_get.any_download(
                url=url,
                **kwargs
            )

            output = sys.stdout.getvalue()
            sys.stdout = old_stdout

            self.after(0, self._log, f"{self.lang['log_complete']}\n{output}")

        except Exception as e:
            sys.stdout = old_stdout
            error_msg = f"{self.lang['log_error']}: {str(e)}"
            self.after(0, self._log, error_msg)
            self.after(0, messagebox.showerror, self.lang['error_download_title'], str(e))

        finally:
            self.after(0, self._download_complete)

    def _download_complete(self):
        """下载完成后的UI更新"""
        self.is_downloading = False
        self.download_btn.config(state='normal', text=self.lang['download_btn'])
        self.progress_bar.stop()
        self.progress_label.config(text=self.lang['status_ready'], foreground='#00ffcc')


def main():
    app = SciFiDownloader()
    app.mainloop()


if __name__ == "__main__":
    main()
