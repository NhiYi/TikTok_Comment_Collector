from datetime import datetime

import pandas as pd
import re
from pathlib import Path

# 1. Thiết lập đường dẫn
BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "du_lieu_csv"
OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_DIR.mkdir(exist_ok=True)

# 2. Từ điển từ viết tắt tiếng Việt
ABBREVIATIONS = {
    "ngta": "người ta",
    "nta": "người ta",
    "m": "mày",
    "t": "tao",
    "cx": "cũng",
    "cug": "cũng",
    "ko": "không",
    "k": "không",
    "kh": "không",
    "hok": "không",
    "hong": "không",
    "mik": "mình",
    "mk": "mình",
    "mn": "mọi người",
    "mng": "mọi người",
    "bn": "bạn",
    "dc": "được",
    "đc": "được",
    "bt": "biết",
    "kb": "không biết",
    "hnay": "hôm nay",
    "hqua": "hôm qua",
    "thik": "thích",
    "iu": "yêu",
    "zui": "vui",
    "nt": "nhắn tin",
    "ib": "inbox",
    "rep": "trả lời",
    "cmt": "bình luận",
    "ny": "người yêu",
    "nyc": "người yêu cũ",
    "nma": "nhưng mà",
    "vs": "với",
    "lm": "làm",
    "r": "rồi",
    "j": "gì",
    "v": "vậy",
    "trc": "trước",
    "bh": "bây giờ",
    "bjo": "bây giờ",
    "tks": "cảm ơn",
    "sr": "xin lỗi",
    "ms": "mới",
    "đg": "đang",
    "nhìu": "nhiều",
    "qt": "quan tâm",
    "qh": "quan hệ",
    "chx": "chưa",
    "chua": "chưa",
    "z": "vậy",
    "thui": "thôi",
    "lun": "luôn",
    "rùi": "rồi",
    "bth": "bình thường"
}

# 3. Tạo biểu thức tìm kiếm
pattern = re.compile(
    r"\b(?:" +
    "|".join(map(re.escape, ABBREVIATIONS.keys())) +
    r")\b",
    re.IGNORECASE
)

# 4. Đọc toàn bộ file CSV
files = list(INPUT_DIR.glob("*.csv"))

if not files:
    raise SystemExit("Không tìm thấy file CSV!")

dataframes = []

for file in files:
    print("Đang đọc:", file.name)

    data = pd.read_csv(
        file,
        encoding="utf-8-sig",
        dtype=str
    )

    dataframes.append(data)

df = pd.concat(dataframes, ignore_index=True)

total_original = len(df)

# 5. Làm sạch dữ liệu
df = df.dropna(subset=["comment", "date"])

df["comment"] = df["comment"].str.strip()

df = df[df["comment"] != ""].copy()

df = df.drop_duplicates()

# 6. Lọc dữ liệu trong 5 năm
df["date"] = pd.to_datetime(
    df["date"],
    errors="coerce"
)

df = df[
    (df["date"] >= "2021-11-24") &
    (df["date"] < "2026-11-25")
].copy()

# 7. Tìm từ viết tắt
def find_abbreviations(comment):
    matches = pattern.findall(comment.lower())
    return list(dict.fromkeys(matches))

df["matches"] = df["comment"].apply(
    find_abbreviations
)

df["tu_viet_tat"] = df["matches"].apply(
    lambda words: ", ".join(words)
)

df["nghia_tham_khao"] = df["matches"].apply(
    lambda words: ", ".join(
        ABBREVIATIONS[word] for word in words
    )
)

df["so_tu_viet_tat_khac_nhau"] = df["matches"].apply(len)

# 8. Chỉ giữ bình luận có từ viết tắt
result = df[
    df["so_tu_viet_tat_khac_nhau"] > 0
].copy()

# 9. Thống kê tần suất xuất hiện
all_words = []

for comment in result["comment"]:
    all_words.extend(
        pattern.findall(comment.lower())
    )

statistics = (
    pd.Series(all_words, dtype=str)
    .value_counts()
    .rename_axis("tu_viet_tat")
    .reset_index(name="tan_suat")
)

statistics["nghia_tham_khao"] = (
    statistics["tu_viet_tat"].map(ABBREVIATIONS)
)

# 10. Chuẩn bị dữ liệu xuất Excel
result = result.drop(columns=["matches"])

result["date"] = result["date"].dt.strftime(
    "%Y-%m-%d"
)

result = result.sort_values(
    by="date",
    ascending=False
)

# Ngăn Excel diễn giải bình luận thành công thức
for col in result.select_dtypes(include=["object", "str"]):
    result[col] = result[col].map(
        lambda x: "'" + x
        if isinstance(x, str)
        and x.startswith(("=", "+", "-", "@"))
        else x
    )

# 11. Xuất file Excel
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

output_file = OUTPUT_DIR / f"TikTok_Comments_{timestamp}.xlsx"

with pd.ExcelWriter(
    output_file,
    engine="openpyxl"
) as writer:

    result.to_excel(
        writer,
        sheet_name="Binh_luan",
        index=False
    )

    statistics.to_excel(
        writer,
        sheet_name="Thong_ke",
        index=False
    )

# 12. Hiển thị kết quả
print("\n" + "=" * 50)
print("TIKTOK COMMENT COLLECTOR")
print("=" * 50)

print("Tổng dữ liệu ban đầu:", total_original)
print("Bình luận hợp lệ:", len(df))
print("Bình luận có từ viết tắt:", len(result))
print("Số loại từ viết tắt:", len(statistics))
print("Tổng lượt xuất hiện:", len(all_words))
print("File Excel:", output_file)

print("=" * 50)
print("XỬ LÝ DỮ LIỆU THÀNH CÔNG!")
