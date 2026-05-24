
import tkinter as tk
from tkinter import messagebox
import random
import sys

messages = [
    "嘿，小陈小涵小艺，你一定过得好啊",
    "生日快乐啊",
    "19岁生日快乐啊",
    "祝你每一天都开心",
    "愿你新的一岁，眼里有光，心中有爱",
    "愿你继续兴致盎然地与世界交手",
    "你像风一样自由，像花一样灿烂",
    "你像向日葵一样，永远朝着阳光生长",
    "你拥有独立思考的能力，不随波逐流",
    "愿你此生尽兴，赤诚善良",
    "愿你所有的愿望都能实现",
    "生日快乐，不管几岁，快乐万岁",
    "愿你遍历山河，觉得人间值得",
    "去爱，去追梦，去成为你想成为的任何人",
    "愿你扬帆远航，抵达梦想的彼岸",
    "愿你体重满减，钱包满赠，发量暴涨，烦恼清零",
    "祝你吃不胖、晒不黑、熬不秃，拥有违反自然规律的超能力！",
    "祝你熬夜赶due不秃头,通宵复习不长痘",
    "祝你早日找到人生方向，别像当年选文理科一样纠结半天",
    "祝你被论文折磨少一点，拿奖学金的机会多一点！",
    "忽有故人心上过，回首山河已是秋",
    "愿你在大学的时光里，多喜乐，长安宁",
    "想你在大学的日子里，眼中有星辰大海，胸中有丘壑万千",
    "盼你在大学的路上，一路有良人相伴。",
    "要好好睡觉，好好吃饭",
    "哈哈哈哈哈哈，每一天都要笑",
    "没事也可以找我哦，我一直都在",
    "我有好多话，但我写不完啊,只愿你每一天过过得不后悔",
    "陈年旧事心头绕，涵养芳华岁月娇",
    "艺展宏图，来日方长",
    "陈迹如烟入梦遥，涵虚清景共良宵。",
    "艺林漫步春风里，且把欢颜寄碧霄。",
    "别把自己累坏了，老发小可是会心疼的",
    "祝你大学生活精彩，少遇到奇葩室友，多吃食堂好吃的",
    "最近天气变化大，记得多穿点衣服，别感冒了",
    "现在多学点本事，以后不管遇到什么风浪都不怕",
    "把当下的每一天都过得充实点，以后回想起来全是美好的回忆",
    "再忙也得记得吃饭呀，身体是革命的本钱",
    "强大女人要争事业运，也要多多休息啊",
    "希望你是独特的，独立的",
    "我的天才女友，要飞向更高的天空啊",
    "不要觉得自己孤立无援，我们永远都在"
]

def get_complementary_colors():
    """
    生成一组协调的颜色组合
    """
    # 从预设的协调颜色组中随机选择一组
    color_sets = [
        # 柔和粉彩系
        ["#FFE5E5", "#000102", "#FFDAB9"],  
        ["#E0F6FF", "#000102", "#07B7FC"],  
        ["#F0FFF0", "#000102", "#90EE90"],  
        ["#FFFACD", "#000102", "#FFD700"],  
        ["#F5DEB3", "#000102", "#EF8D0E"],  
        ["#DDA0DD", "#000102", "#B44BCF"],  
        ["#F0E68C", "#000102", "#EDE5D7"],  
        ["#AFEEEE", "#000102", "#4FCDDE"],  
    ]
    return random.choice(color_sets)

def get_random_position(root,width = 380,height = 200):
    """
    获取随机位置,避开屏幕边缘
    """
    screen_w = root.winfo_screenwidth()
    screen_h = root.winfo_screenheight()

    margin_x = 50
    margin_y = 60

    max_x = screen_w - width - margin_x
    max_y = screen_h - height - margin_y
    
    x = random.randint(margin_x,max_x)
    y = random.randint(margin_y,max_y)
    return x,y

def show_macaron_popup(root,msg,title="🌸To best friend"):
    """
    创建一个新的弹窗窗口，显示祝福语
    """
     # 获取一组协调的颜色
    colors = get_complementary_colors()
    bg_color = colors[0]      # 背景色
    text_color = colors[1]    # 文字颜色
    button_color = colors[2]  # 按钮颜色
    top = tk.Toplevel(root)
    top.title(title)
    top.geometry("380x200")
    top.configure(bg = bg_color)

    label = tk.Label(top,
                     text = msg,
                     bg = bg_color,
                     font = ("Microsoft YaHei",16,"normal"),
                     wraplength = 340,
                     justify = "center",
                     fg = text_color)
    label.pack(pady = 30)

    btn = tk.Button(top,
                    text = "✓ 收到啦~",
                    command = top.destroy,
                    bg = bg_color,
                    fg = button_color,
                    relief = "flat",
                    font = ("Arial",13,"bold"),
                    padx = 20)
    x,y = get_random_position(root,380,200)
    top.geometry(f"+{x}+{y}")
    btn.pack()

   
def show_messages(root,index = 0):
    #核心逻辑，用来按顺序显示message列表的祝福语
    try:
        show_macaron_popup(root,messages[index])
    except Exception as e:
        print(f"💥 弹窗创建失败: {e}", file=sys.stderr)
        root.quit()
        return
       
    next_index = (index + 1) % len(messages)
    if next_index == 0:
        result = messagebox.askyesno(
            title = "✨祝福完成啦",
            message="所有心里话我都说完了\n你要退出吗"
        )
        if result:
            root.quit()
        else:
            root.after(1400,show_messages,root,0)
    else:
        root.after(1400, show_messages,root,next_index)

root = tk.Tk()
root.withdraw()
show_messages(root,0)
root.mainloop()   