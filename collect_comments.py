
from playwright.sync_api import sync_playwright
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
URL_FILE = BASE_DIR / "video_urls.txt"
DATA_DIR = BASE_DIR / "du_lieu_csv"

DATA_DIR.mkdir(exist_ok=True)

urls = [
    line.strip()
    for line in URL_FILE.read_text(
        encoding="utf-8-sig"
    ).splitlines()
    if line.strip()
]

if not urls:
    raise SystemExit("Chua co link video TikTok!")

results = []

with sync_playwright() as p:

    browser = p.chromium.launch(
        headless=False
    )

    page = browser.new_page()

    for url in urls:

        print("\nDang mo video:", url)

        page.goto(
            url,
            timeout=60000,
            wait_until="domcontentloaded"
        )

        input(
            "Mo phan binh luan tren trinh duyet, "
            "sau do nhan Enter..."
        )

        comments = page.locator(
            '[data-e2e="comment-level-1"]'
        ).all()

        print("So binh luan tim thay:", len(comments))

        for item in comments:

            text = item.inner_text().strip()

            if text:

                results.append({
                    "comment_id": "",
                    "video_url": url,
                    "date": "",
                    "comment": text
                })

                print(text)

    browser.close()

df = pd.DataFrame(
    results,
    columns=[
        "comment_id",
        "video_url",
        "date",
        "comment"
    ]
)

df = df.drop_duplicates(
    subset=["video_url", "comment"]
)

output_file = DATA_DIR / "comments_tiktok_raw.csv"

df.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)

print("\n==============================")
print("THU THAP BINH LUAN TIKTOK")
print("==============================")
print("Tong so binh luan:", len(df))
print("File CSV:", output_file)


from datetime import datetime

# Tạo thư mục xuất Excel
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

# Đặt tên file theo ngày giờ thu thập
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

excel_file = OUTPUT_DIR / f"TikTok_Raw_{timestamp}.xlsx"

# Ngăn nội dung bình luận trở thành công thức Excel
excel_df = df.copy()

for col in excel_df.columns:
    excel_df[col] = excel_df[col].map(
        lambda x: "'" + x
        if isinstance(x, str)
        and x.startswith(("=", "+", "-", "@"))
        else x
    )

# Xuất Excel
excel_df.to_excel(
    excel_file,
    index=False,
    engine="openpyxl"
)

print("Xuat Excel thanh cong!")
print("File Excel:", excel_file)