from moviepy.editor import TextClip
from moviepy.config import change_settings

# 🟢 ชี้เป้าไปที่ไฟล์ magick.exe
change_settings({"IMAGEMAGICK_BINARY": r"C:\Program Files\ImageMagick-7.1.2-Q16-HDRI\magick.exe"})

def create_text_overlay(text, duration, video_size):
    """
    สร้าง Text Clip แบบพื้นหลังโปร่งใส จัดวางตรงกลางจอ
    """
    font_path = "PlaypenSansThai-Bold.ttf" # ต้องมีไฟล์นี้ในโฟลเดอร์โปรเจกต์
    
    # --- 🚨 แก้ไขการตั้งค่า TextClip ตรงนี้ ---
    txt_clip = TextClip(
        text, 
        fontsize=80,
        font=font_path, 
        color='white',          # 🟢 เปลี่ยนสีตัวอักษรเป็นสีดำ
        stroke_color='black',   # 🟢 เพิ่มสีขอบเป็นสีขาว
        stroke_width=3          # 🟢 กำหนดความหนาของขอบ (สามารถปรับตัวเลขเพิ่ม/ลดความหนาได้ตามต้องการ)
    )
    
    # --- 🚨 แก้ไขการตั้งค่าตำแหน่งตรงนี้ ---
    return txt_clip.set_duration(duration).set_position('center')