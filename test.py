import os
import re

ROOT = r"C:\Users\User\Documents\Export_ONET_M3\Results_ONET_M3\R8\95_Sci_ONET_M3_R8"
# 🔁 แก้ <your_user> ให้ตรงเครื่องคุณ

patterns = [
    r"(cndts\d+_onet_m3_[a-z]+_r\d+)_.*\.csv$",
    r"(poll_cndts\d+_onet_m3_r\d+)_.*\.csv$",
    r"(onec_poll_cndts\d+_onet_m3_r\d+)_.*\.csv$",
]

for root, dirs, files in os.walk(ROOT):
    for fname in files:
        if not fname.lower().endswith(".csv"):
            continue

        new_name = fname
        for pat in patterns:
            new_name = re.sub(pat, r"\1.csv", new_name)

        if new_name != fname:
            old_path = os.path.join(root, fname)
            new_path = os.path.join(root, new_name)

            print(f"[RENAME] {old_path} -> {new_name}")
            os.rename(old_path, new_path)
