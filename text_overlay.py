from moviepy.editor import TextClip
from moviepy.config import change_settings

# 🟢 ชี้เป้าไปที่ไฟล์ magick.exe ( citation provided for path and settings )
change_settings({"IMAGEMAGICK_BINARY": r"C:\Program Files\ImageMagick-7.1.2-Q16-HDRI\magick.exe"})

def create_text_overlay(text, duration, video_size):
    """
    สร้าง Text Clip แบบพื้นหลังโปร่งใส จัดวางตรงกลางจอ
    (ยกเลิกการกำหนดขนาด 80% และ word wrap เพื่อให้ได้ look เหมือน image_12.png)
    """
    font_path = "Sarabun-Bold.ttf" # ต้องมีไฟล์นี้ในโฟลเดอร์โปรเจกต์
    
    # --- 🚨 แก้ไขการตั้งค่า TextClip ตรงนี้ ---
    txt_clip = TextClip(
        text, 
        fontsize=70,         # ขนาดตัวอักษร 70 ( confirms font size was 70 )
        font=font_path, 
        color='white',       # สีตัวอักษร 
        # bg_color='black',  # ❌ 🚨 (NEW: ลบพื้นหลังทึบออก) ลบบรรทัดนี้เพื่อให้พื้นหลังโปร่งใส
        # size=(video_size[0] * 0.8, None), # ❌ (ลบการจำกัดความกว้าง) ยกเลิกขนาดจำกัดเพื่อให้กล่องพอดีคำ
        # method='caption'     # ❌ (ลบ auto wrapping) ยกเลิก auto wrap เพื่อให้ได้ look ข้อความบรรทัดเดียว
    )
    
    # --- 🚨 แก้ไขการตั้งค่าตำแหน่งตรงนี้ ---
    # ของเดิม: txt_clip = txt_clip.set_duration(duration).set_position(('center', 50)) ( provided for previous vertical position )
    # 🟢 🚨 (NEW: จัดวางตรงกลางจอ) เปลี่ยนตำแหน่ง vertical alignment จาก 50 เป็น 'center' 
    return txt_clip.set_duration(duration).set_position('center')