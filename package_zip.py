import shutil
import os
import zipfile

base_src = r"C:\Users\AYUSH DIXIT\.gemini\antigravity\scratch\shivani-qa-interface"
dist_dir = r"C:\Users\AYUSH DIXIT\.gemini\antigravity\scratch\shivani_chatbot"

if os.path.exists(dist_dir):
    shutil.rmtree(dist_dir)
os.makedirs(dist_dir, exist_ok=True)

files = [
    "server.py",
    "dataset_1000_questions.json",
    "index.html",
    "run.bat",
    "run.sh",
    "HOW_TO_RUN.txt",
    "README.md",
    "requirements.txt",
    "Procfile",
    "render.yaml",
    "test_books_and_combinations.py",
    "test_character_names_verified.py",
    "test_individual_designations.py",
    "test_mother_and_relatives.py",
    "run_sample_tests.py"
]

for f in files:
    src_f = os.path.join(base_src, f)
    if os.path.exists(src_f):
        shutil.copy2(src_f, os.path.join(dist_dir, f))

zip_path = r"C:\Users\AYUSH DIXIT\.gemini\antigravity\scratch\shivani_chatbot_complete.zip"
if os.path.exists(zip_path):
    os.remove(zip_path)

with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
    for root, dirs, fnames in os.walk(dist_dir):
        for fname in fnames:
            full_path = os.path.join(root, fname)
            rel_path = os.path.relpath(full_path, os.path.dirname(dist_dir))
            zipf.write(full_path, rel_path)

print(f"SUCCESS: Zip created at {zip_path} ({os.path.getsize(zip_path)} bytes)")
