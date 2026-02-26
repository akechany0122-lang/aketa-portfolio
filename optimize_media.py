import os
import re
from PIL import Image

def convert_to_webp(directory, quality=80):
    total_original = 0
    total_new = 0
    converted_files = {}

    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.lower().endswith(('.png', '.jpg', '.jpeg')):
                source_path = os.path.join(root, file)
                # Keep original name but change extension
                file_basename = os.path.splitext(file)[0]
                target_path = os.path.join(root, file_basename + ".webp")
                
                try:
                    with Image.open(source_path) as img:
                        original_size = os.path.getsize(source_path)
                        img.save(target_path, "WEBP", quality=quality)
                        new_size = os.path.getsize(target_path)
                        
                        total_original += original_size
                        total_new += new_size
                        converted_files[source_path] = target_path
                        print(f"[{file}] {original_size/1024/1024:.1f}MB -> {new_size/1024/1024:.1f}MB")
                        
                        # Only delete if conversion was successful and it was actually smaller
                        if new_size < original_size:
                            os.remove(source_path)
                        else:
                            # If for some reason webp is bigger, keep png and remove webp (rare)
                            os.remove(target_path)
                            print(f"Skipped {file} (WebP was not smaller)")
                except Exception as e:
                    print(f"Failed to convert {file}: {e}")

    print(f"\nOptimization Finished!")
    print(f"Original Size: {total_original/1024/1024:.1f} MB")
    print(f"Optimized Size: {total_new/1024/1024:.1f} MB")
    print(f"Total Saving: {(total_original - total_new)/1024/1024:.1f} MB")

def update_code_references(main_js_path):
    if not os.path.exists(main_js_path):
        print(f"Could not find {main_js_path}")
        return

    with open(main_js_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Regex to find .png or .jpg inside portfolioData or strings
    # Pattern looks for "pages/... .png" or "pages/... .jpg"
    new_content = re.sub(r'pages/(.*?)\.(png|jpg|jpeg)', r'pages/\1.webp', content)

    with open(main_js_path, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print(f"Updated references in {main_js_path}")

if __name__ == "__main__":
    base_dir = "/Users/yuyaaketa/.gemini/antigravity/scratch/PORTFOLIO"
    pages_dir = os.path.join(base_dir, "pages")
    main_js = os.path.join(base_dir, "main.js")
    
    convert_to_webp(pages_dir)
    update_code_references(main_js)
