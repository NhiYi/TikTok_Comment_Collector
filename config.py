
from pathlib import Path

# Đường dẫn dự án
BASE_DIR = Path(__file__).resolve().parent

# Thư mục lưu trữ
DATA_DIR = BASE_DIR / "du_lieu_csv"
OUTPUT_DIR = BASE_DIR / "output"
LOG_DIR = BASE_DIR / "logs"

# Danh sách video TikTok
VIDEO_URL_FILE = BASE_DIR / "video_urls.txt"

# Khoảng thời gian thu thập 5 năm
START_DATE = "2021-11-24"
END_DATE = "2026-11-24"

# Ngôn ngữ mục tiêu
LANGUAGE = "vi"

# Mã hóa dữ liệu
ENCODING = "utf-8-sig"

# Tự động tạo thư mục
for folder in [DATA_DIR, OUTPUT_DIR, LOG_DIR]:
    folder.mkdir(parents=True, exist_ok=True)
