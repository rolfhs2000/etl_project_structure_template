```
etl_project_structure_template
├─ config
│  ├─ logging_config.py                         # (Tùy chọn) Cấu hình chi tiết cho Logging
│  ├─ settings.py                               # Thiết lập API keys, đường dẫn, hằng số
│  └─ __init__.py
├─ data
│  ├─ interim
│  ├─ processed                                 # <-- Khu vực Đích: Lưu dữ liệu đã chuyển đổi
│  └─ raw                                       # <-- Staging Area: Lưu dữ liệu thô
├─ README.md                                    # Tài liệu mô tả dự án
├─ requirements.txt                             # Danh sách Dependency của dự án
├─ sql
│  ├─ queries
│  └─ schema
│     ├─ create_tables.sql
│     ├─ create_tables_raw.sql
│     └─ gen_drop_if_exist.ipynb
├─ src
│  ├─ extract                                   # Giai đoạn E: Gọi API, lưu dữ liệu thô
│  │  ├─ data_extractor.py
│  │  └─ __init__.py
│  ├─ load                                      # Giai đoạn L: Tải dữ liệu vào đích
│  │  ├─ data_loader.py
│  │  └─ __init__.py
│  ├─ main.py                                   # Run pipeline
│  ├─ transform                                 # Giai đoạn T: Chuyển đổi logic nghiệp vụ
│  │  ├─ business_rules                         # Tính toán KPI, gán loại
│  │  │  └─ core_transform.py
│  │  ├─ cleaning                               # Xử lý giá trị thiếu, định dạng
│  │  ├─ modeling
│  │  ├─ orchestrator.py                        # Điều phối các bước Transform
│  │  └─ __init__.py
│  └─ utils                                     # Các tiện ích dùng cho ETL
│     ├─ DBConnector.py
│     ├─ HTTPClient.py
│     └─ __init__.py
├─ tests
│  ├─ fixtures                                  # Data mẫu cho unit test
│  │  ├─ expected_clean_data.csv
│  │  └─ raw_youtube_data.json
│  ├─ integration                               # Test các module tích hợp từ bên ngoài (API,...), pipeline,...
│  │  ├─ run.txt
│  │  └─ test_pipeline_flow.py
│  ├─ run.txt
│  ├─ tree.md
│  ├─ unit
│  │  ├─ requirements.txt                       # Dependency unit test
│  │  ├─ run.txt
│  │  ├─ test_extractor.py                      # Unit Test cho package Extract
│  │  ├─ test_transform.py                      # Unit Test cho package Transform
│  │  └─ __init__.py
│  └─ __init__.py
├─ utils                                        # Các tiện ích dùng chung của dự án
└─ __init__.py

```
