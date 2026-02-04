# 合併多個 CSV 題庫（資料前處理用）

import pandas as pd
import glob
import re

all_rows = []

# 讀取目前目錄下所有 CSV
csv_files = glob.glob("*.csv")

if not csv_files:
    print("❌ 找不到任何 CSV")
    exit()

for csv_file in csv_files:
    # 跳過已合併完成的總題庫，避免重複讀取
    if csv_file == "ipas_question_bank.csv":
        continue

    print(f"📄 讀取：{csv_file}")

    df = pd.read_csv(csv_file)

    # 基本資料檢查：無題號或空資料則略過
    if "question_no" not in df.columns or df.empty:
        print(f"⚠️ 跳過（無有效題目）：{csv_file}")
        continue

    # 從檔名解析年份與科目
    year_match = re.search(r"\d{3}-\d", csv_file)
    year = year_match.group(0) if year_match else None

    if "技術" in csv_file:
        subject = "資訊安全技術概論"
    elif "管理" in csv_file:
        subject = "資訊安全管理概論"
    else:
        subject = None

    # 補齊統一欄位
    df["year"] = year
    df["subject"] = subject
    df["source_file"] = csv_file

    all_rows.append(df)

# 合併所有題庫
final_df = pd.concat(all_rows, ignore_index=True)

# 輸出合併後題庫
final_df.to_csv("ipas_question_bank.csv", index=False, encoding="utf-8-sig")

print(f"\n✅ 合併完成，共 {len(final_df)} 題")
print("📦 輸出檔案：ipas_question_bank.csv")
