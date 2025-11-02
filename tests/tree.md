```
youtube_etl_project/
├── tests/
│   ├── __init__.py           # Đánh dấu thư mục là một package Python
│   ├── unit/                 # <-- Kiểm thử Unit: Logic độc lập (Transform)
│   │   ├── __init__.py
│   │   └── test_transform.py # Kiểm thử hàm chuyển đổi, tính toán KPI
│   ├── integration/          # <-- Kiểm thử Tích hợp: Tương tác giữa các modules
│   │   ├── __init__.py
│   │   └── test_pipeline_flow.py # Kiểm tra E -> T hoặc T -> L | File Integration Test
│   ├── fixtures/             # <-- Nơi chứa dữ liệu giả định/mong đợi
│   │   ├── raw_youtube_data.json # Dữ liệu thô giả lập từ API
│   │   └── expected_clean_data.csv # Dữ liệu đầu ra mong đợi
│       └── expected_clean_data.csv # <-- Cần file này cho Integration Test
│   └── conftest.py           # (Tùy chọn, nếu dùng pytest) Thiết lập chung cho test
```
