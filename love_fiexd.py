import tkinter as tk
from tkinter import messagebox
import time
import threading
import random
import sys

# 全局异常捕获（关键！）
def handle_exception(exc_type, exc_value, exc_traceback):
    print(f"🚨 致命错误: {exc_type.__name__}: {exc_value}", file=sys.stderr)
    import traceback
    traceback.print_exception(exc_type, exc_value, exc_traceback, file=sys.stderr)
sys.excepthook = handle_exception

messages = [
    "嘿，小陈小涵小艺，你一定过得好啊",
    "生日快乐啊",
    "19岁生日快乐啊",
    # ...（保留你原有的47条消息）...
    "我有好多话，但我写不完啊",
]

def get_random_position(width=380, height=200):
    screen_w = root.winfo_screenwidth()
    screen_h = root.winfo_screenheight()
    margin_x = 50
    margin_y = 60
    max_x = screen_w - width - margin_x
    max_y = screen_h - height - margin_y
    x = random.randint(margin_x, max_x)
    y = random.randint(margin_y, max_y)
    return x, y

def show_macaron_popup(msg, title="🌸To best friend"):
    top = tk.Toplevel(root)
    top.title(title)
    top.geometry("380x200")  # ✅ 一定是 x！
    top.configure(bg="#FFF8E7")
    top.transient(root)
    top.grab_set()
    top.lift()
    top.focus_force()

    label = tk.Label(
        top,
        text=msg,
        bg="#FFF8E7",
        font=("Microsoft YaHei", 11),
        wraplength=340,
        justify="center",
        fg="#5D4037"
    )
    label.pack(pady=30)

    btn = tk.Button(
        top,
        text="✓ 收到啦~",
        command=top.destroy,
        bg="#FFB6C1",
        fg="white",
        relief="flat",
        font=("Arial", 9, "bold"),
        padx=20
    )
    btn.pack(pady=10)

    x, y = get_random_position(380, 200)
    top.geometry(f"+{x}+{y}")

def show_messages(index=0):
    try:
        show_macaron_popup(messages[index])
    except Exception as e:
        print(f"💥 弹窗创建失败: {e}", file=sys.stderr)
        root.quit()
        return

    next_index = (index + 1) % len(messages)
    if next_index == 0:
        result = messagebox.askyesno(
            title="✨祝福完成啦",
            message="所有话我都说完了\n你要退出吗？"
        )
        if result:
            root.quit()
        else:
            root.after(2000, show_messages, next_index)
    else:
        root.after(2000, show_messages, next_index)

# 主程序
root = tk.Tk()
root.withdraw()  # 隐藏主窗口
show_messages(0)
root.mainloop()