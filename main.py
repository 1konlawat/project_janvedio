import os
import random
from datetime import datetime
from pathlib import Path
from PIL import Image, ImageOps
import numpy as np

# --- 🛠️ MONKEY PATCH: แก้บัค MoviePy ตีกับ Pillow เวอร์ชันใหม่ ---
if not hasattr(Image, 'ANTIALIAS'):
    Image.ANTIALIAS = Image.Resampling.LANCZOS
# ----------------------------------------------------------------

print("🔄 กำลังโหลดเอ็นจิ้น AI และระบบตัดต่อ V7.6 (Integrated Filter + Text Hook)... (กรุณารอสักครู่)")
from moviepy.editor import ImageClip, concatenate_videoclips, CompositeVideoClip
from rembg import remove

# 🟢 ดึงเครื่องมือฟิลเตอร์มาจากไฟล์ video_filters.py
from video_filters import apply_ai_bypass_filter

# 🟢 ดึงเครื่องมือสร้างข้อความมาจากไฟล์ text_overlay.py 
from text_overlay import create_text_overlay

# ==========================================
# 1. ตั้งค่า Path ระบบ
# ==========================================
BASE_DIR = Path(__file__).parent.resolve()
ASSETS_DIR = BASE_DIR / "assets"
OUTPUT_DIR = BASE_DIR / "output"
LOG_DIR = BASE_DIR / "logs"
CACHE_DIR = BASE_DIR / "cache"

PRODUCTION_LOG = LOG_DIR / "production_log.txt"
USED_ASSETS_LOG = LOG_DIR / "used_assets.txt"

for directory in [CACHE_DIR, OUTPUT_DIR, LOG_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

OVERLAY_BLOCKS = [
    {"bg_color": "red", "fg_color": "yellow"},   
    {"bg_color": "yellow", "fg_color": "green"}, 
    {"bg_color": "green", "fg_color": "orange"}, 
    {"bg_color": "orange", "fg_color": "blue"},  
    {"bg_color": "blue", "fg_color": "red"}      
]

# ==========================================
# 2. ฟังก์ชันย่อย
# ==========================================
def get_random_hook(file_path):
    if not file_path.exists():
        return "สไตล์การแต่งตัวแนวสตรีทแวร์ยอดนิยม"
    with open(file_path, mode='r', encoding='utf-8') as file:
        hooks = [line.strip() for line in file.readlines() if line.strip()]
    return random.choice(hooks) if hooks else "สไตล์การแต่งตัวแนวสตรีทแวร์ยอดนิยม"

def load_used_assets():
    if not USED_ASSETS_LOG.exists():
        return set()
    with open(USED_ASSETS_LOG, "r", encoding="utf-8") as file:
        return set(line.strip() for line in file.readlines() if line.strip())

def save_used_asset(asset_path):
    with open(USED_ASSETS_LOG, "a", encoding="utf-8") as file:
        file.write(f"{asset_path}\n")

def process_and_cache_images(img_path, color_name):
    input_image = Image.open(img_path).convert("RGBA")
    try:
        input_image = ImageOps.exif_transpose(input_image)
    except:
        pass
    
    master_image = ImageOps.fit(input_image, (1080, 1920), Image.Resampling.LANCZOS)
    full_cache_path = CACHE_DIR / f"{color_name}_full.png"
    master_image.convert("RGB").save(full_cache_path)
    
    print(f"    ✂️ AI กำลังเจาะลบพื้นหลังรูปที่สุ่มได้ (สล็อต {color_name})...")
    nobg_image = remove(master_image.convert("RGBA"))
    
    nobg_cache_path = CACHE_DIR / f"{color_name}_nobg.png"
    nobg_image.save(nobg_cache_path)
    
    print(f"    ✅ จัดเตรียมเลเยอร์สล็อต {color_name} เรียบร้อย!")
    return str(full_cache_path), str(nobg_cache_path)

# ==========================================
# 3. โครงสร้างหลัก (Main Pipeline)
# ==========================================
def generate_overlay_fashion_video(target_dir, output_path, hook_text, clip_index):
    colors_keys = ['red', 'yellow', 'green', 'orange', 'blue']
    used_assets = load_used_assets()
    selected_outfits = {}
    
    print(f"\n🎲 [{clip_index}] เริ่มต้นสุ่มคอลเลกชันเสื้อผ้าแบบอิสระ...")
    
    all_images = [str(f) for f in target_dir.iterdir() if f.is_file() and f.suffix.lower() in ('.png', '.jpg', '.jpeg')]
    
    if len(all_images) < 5:
        print(f"⚠️ โฟลเดอร์ {target_dir.name} มีรูปไม่ถึง 5 รูป! ข้ามการทำคลิปนี้...")
        return False
        
    fresh_images = [img for img in all_images if img not in used_assets]
    final_pool = fresh_images if len(fresh_images) >= 5 else all_images
    chosen_images = random.sample(final_pool, 5)

    for idx, key in enumerate(colors_keys):
        chosen_img = chosen_images[idx]
        save_used_asset(chosen_img)
        print(f"  🔹 สล็อต [{key.upper()}] สุ่มได้ภาพ: {Path(chosen_img).name}")
        
        full_cache, nobg_cache = process_and_cache_images(chosen_img, key.upper())
        selected_outfits[key] = {
            'full_cache_path': full_cache,
            'nobg_cache_path': nobg_cache
        }

    all_track_clips = []
    print("\n🎞️ เริ่มคำนวณไทม์ไลน์ระบบ Dynamic Time Allocation (เป้าหมาย 16.0 วินาที)...")
    
    TOTAL_DURATION = 16.0      
    TOTAL_LOOPS = 3             
    BASE_DURATION = TOTAL_DURATION / TOTAL_LOOPS  
    NUM_BLOCKS = len(OVERLAY_BLOCKS)              
    BLOCK_DURATION = BASE_DURATION / NUM_BLOCKS   
    FG_DURATION = BLOCK_DURATION * (0.5 / 1.5)    
    FG_START_OFFSET = BLOCK_DURATION - FG_DURATION 

    for idx, block in enumerate(OVERLAY_BLOCKS):
        bg_color = block["bg_color"]
        fg_color = block["fg_color"]
        start_time = idx * BLOCK_DURATION  

        # 1. เลเยอร์ฐานล่าง
        bg_path = selected_outfits[bg_color]['full_cache_path']
        bg_clip = ImageClip(bg_path).set_duration(BLOCK_DURATION).set_start(start_time)
        all_track_clips.append(bg_clip)

        # 2. เลเยอร์ซ้อนบน
        fg_path = selected_outfits[fg_color]['nobg_cache_path']
        fg_clip = ImageClip(fg_path).set_duration(FG_DURATION).set_start(start_time + FG_START_OFFSET).set_position((0, 0))
        all_track_clips.append(fg_clip)

    # ประกอบโครงสร้างภาพหลัก
    base_video = CompositeVideoClip(all_track_clips, size=(1080, 1920)).set_duration(BASE_DURATION)
    
    # ----------------------------------------------------
    # 🟢 เพิ่มเลเยอร์ Text Hook วางซ้อนบนภาพ (แสดงตลอดคลิป)
    # ----------------------------------------------------
    print(f"✍️ กำลังพิมพ์ข้อความฮุก: '{hook_text}' ลงบนวิดีโอ (แสดงตลอดคลิป)...")
    text_clip = create_text_overlay(hook_text, duration=BASE_DURATION, video_size=(1080, 1920))
    video_with_text = CompositeVideoClip([base_video, text_clip]).set_duration(BASE_DURATION)
    # ----------------------------------------------------
    
    # วนลูป 3 รอบเพื่อให้ได้ความยาว 16 วินาที
    final_video = concatenate_videoclips([video_with_text] * TOTAL_LOOPS, method="compose")
    
    # ----------------------------------------------------
    # 🟢 โยนคลิปไปเข้าฟังก์ชันล้างพิกเซลหลบ AI
    # ----------------------------------------------------
    final_video = apply_ai_bypass_filter(final_video)
    
    # ส่งออกไฟล์
    # ส่งออกไฟล์
    final_video.write_videofile(
        str(output_path), 
        fps=30, 
        bitrate="5000k", 
        codec="h264_nvenc",                    # 👈 อย่าลืมใส่ลูกน้ำ (,) ตรงนี้
        preset="fast",                         # 👈 อย่าลืมใส่ลูกน้ำ (,) ตรงนี้ด้วย
        ffmpeg_params=["-pix_fmt", "yuv420p"]  # 👈 บรรทัดแก้สีเพี้ยน (ไม่ต้องมีลูกน้ำเพราะเป็นบรรทัดสุดท้าย)
    )
    9
    print(f"🎉 สร้างสำเร็จเสร็จสิ้น! บันทึกไฟล์เร่งบีทความยาว 16.0 วินาทีไว้ที่: {output_path}")
    return True

# ==========================================
# 4. เมนูสั่งการระบบ
# ==========================================
if __name__ == "__main__":
    print("=======================================================")
    print(" 🚀 เครื่องจักร AI ระบบผลิตวิดีโออัตโนมัติ V7.6")
    print("    [INTEGRATED FILTER + TEXT HOOK + 16.0S HIGH-PACED]")
    print("=======================================================\n")
    
    categories = [d.name for d in ASSETS_DIR.iterdir() if d.is_dir()]
    if not categories:
        print("🔴 ข้อผิดพลาด: ไม่พบโฟลเดอร์หมวดหมู่สินค้าใดๆ ในโฟลเดอร์ assets/")
        exit()

    tasks = [] # ตัวแปรสำหรับเก็บคิวงานทั้งหมด

    # ---------------------------------------------------------
    # เฟส 1: รับคำสั่งทั้งหมดรวดเดียว จัดใส่คิว
    # ---------------------------------------------------------
    while True:
        print("\n📁 กรุณาเลือกหมวดหมู่สินค้าที่ต้องการนำมาทำวิดีโอ:")
        for i, cat in enumerate(categories, 1):
            print(f"   [{i}] {cat}")
        
        try:
            cat_choice = int(input("\n👉 พิมพ์หมายเลขหมวดหมู่: ").strip())
            category_name = categories[cat_choice - 1]
            target_dir = ASSETS_DIR / category_name
            dynamic_csv_path = BASE_DIR / "hooks" / f"{category_name}.csv"
        except (ValueError, IndexError):
            print("🔴 กรอกหมายเลขไม่ถูกต้อง กรุณาลองใหม่")
            continue 

        try:
            num_clips = int(input(f"👉 ต้องการสร้างวิดีโอหมวด '{category_name}' จำนวนกี่คลิป?: ").strip())
        except ValueError:
            print("🔴 กรุณากรอกเฉพาะตัวเลขจำนวนเต็มเท่านั้น")
            continue
            
        if num_clips <= 0:
            print("🔴 จำนวนคลิปต้องมากกว่า 0 คลิปขึ้นไป")
            continue

        # เก็บงานรอบนี้ลงในคิว
        tasks.append({
            "category_name": category_name,
            "target_dir": target_dir,
            "num_clips": num_clips,
            "dynamic_csv_path": dynamic_csv_path
        })

        # ถามว่าจะจัดคิวหมวดอื่นเพิ่มไหม
        continue_choice = input("\n👉 ต้องการเลือกหมวดหมู่สินค้าอื่นเข้าคิวเพิ่มอีกไหม? (y/n, พิมพ์ n เพื่อเริ่มรันทั้งหมด): ").strip().lower()
        if continue_choice in ['n', 'no', 'ไม่']:
            break

    # ---------------------------------------------------------
    # เฟส 2: ประมวลผลรวดเดียวตามคิวที่จัดไว้
    # ---------------------------------------------------------
    print("\n=======================================================")
    print(f"⚙️ เริ่มต้นการผลิตทั้งหมด {len(tasks)} คิวงาน... (สามารถปล่อยเครื่องรันทิ้งไว้ได้เลย)")
    print("=======================================================")

    total_success_count = 0
    total_requested = sum(task['num_clips'] for task in tasks)
    program_start_time = datetime.now()

    # ดึงคิวงานออกมาทำทีละงาน
    for task_idx, task in enumerate(tasks, 1):
        cat_name = task["category_name"]
        target_dir = task["target_dir"]
        num_clips = task["num_clips"]
        csv_path = task["dynamic_csv_path"]

        print(f"\n📦 [คิวที่ {task_idx}/{len(tasks)}] กำลังผลิตหมวด: {cat_name} จำนวน {num_clips} คลิป")

        if not csv_path.exists():
            print(f"⚠️ แจ้งเตือน: ไม่พบไฟล์ข้อความ {csv_path.name} ระบบจะใช้ข้อความสำรองแทนไปก่อน")

        session_success = 0
        
        # เริ่มผลิตคลิปในคิวนี้
        for i in range(1, num_clips + 1):
            print(f"\n🎬 [กำลังผลิตคลิปที่ {i}/{num_clips} ของหมวด: {cat_name}] -------------------------")
            
            hook_text = get_random_hook(csv_path)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_filename = f"overlay_16s_{timestamp}_{random.randint(100, 999)}.mp4"
            final_output_path = OUTPUT_DIR / output_filename
            
            success = generate_overlay_fashion_video(target_dir, final_output_path, hook_text, i)
            if success:
                session_success += 1
                total_success_count += 1
                
        print(f"✅ [เสร็จสิ้นคิวที่ {task_idx}] หมวด {cat_name} เจนสำเร็จ: {session_success}/{num_clips} คลิป")

    # สรุปผลรวมเมื่อทำครบทุกคิว
    print("\n=======================================================")
    print(f"🎉 [สายพานหยุดรัน] เจนผ่านสำเร็จรวมทั้งหมด: {total_success_count}/{total_requested} คลิป")
    print(f"⏱️ เวลาที่ใช้รวมทั้งสิ้น: {(datetime.now() - program_start_time).total_seconds():.2f} วินาที")
    print(f"📂 เปิดดูผลงานที่: {OUTPUT_DIR}")
    print("=======================================================")