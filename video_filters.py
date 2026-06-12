import random
import numpy as np

def apply_ai_bypass_filter(clip):
    """
    ฟังก์ชันสำหรับดึงไปใช้ใน main.py 
    เพื่อบิดค่าสี RGB 2-3% หลบการตรวจจับพิกเซลซ้ำของ AI
    """
    r_factor = random.uniform(0.97, 1.03)
    g_factor = random.uniform(0.97, 1.03)
    b_factor = random.uniform(0.97, 1.03)
    
    print(f"     🎨 กำลังสาดฟิลเตอร์ล้างพิกเซล (R:{r_factor:.2f}, G:{g_factor:.2f}, B:{b_factor:.2f})")

    def filter_pixels(image):
        # เอาค่าสีเดิมมาคูณกับตัวแปรสุ่ม 
        new_image = image * np.array([r_factor, g_factor, b_factor])
        # บังคับไม่ให้ค่าสีเกิน 255 (ป้องกันภาพช็อต)
        return np.clip(new_image, 0, 255).astype('uint8')

    # สวมฟิลเตอร์ลงไปในคลิปที่ถูกส่งมา
    return clip.fl_image(filter_pixels)