from moviepy.editor import TextClip
from moviepy.config import change_settings

# 🟢 ชี้เป้าไปที่ไฟล์ magick.exe
change_settings({"IMAGEMAGICK_BINARY": r"C:\Program Files\ImageMagick-7.1.2-Q16-HDRI\magick.exe"})

def create_text_overlay(text, duration, video_size):
    """
    สร้าง Text Clip แบบพื้นหลังโปร่งใส จัดวางตรงกลางจอ
    """
    font_path = "PlaypenSansThai-Bold.ttf" # ต้องมีไฟล์นี้ในโฟลเดอร์โปรเจกต์
    
    txt_clip = TextClip(
        text, 
        fontsize=80,
        font=font_path, 
        color='white',          
        stroke_color='black',   
        stroke_width=3          
    )
    
    return txt_clip.set_duration(duration).set_position('center')