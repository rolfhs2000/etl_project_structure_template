# youtube_etl_project/tests/integration/test_pipeline_flow.py

import unittest
import os
import json
import pandas as pd
from unittest.mock import patch
import requests_mock

# Import các hàm từ các giai đoạn E, T, L
from config.settings import YOUTUBE_API_URL, PROCESSED_DATA_PATH
from src.extract.data_extractor import extract_channel_stats, RAW_DATA_PATH
from src.transform.orchestrator import run_transform_pipeline
from src.load.data_loader import load_to_csv # Mặc dù Load được gọi trong main, ta test hàm này
                                             # để kiểm tra đầu ra Load.

# Đường dẫn đến file fixture
FIXTURE_PATH = 'tests/fixtures/raw_youtube_data.json'
EXPECTED_CSV_PATH = 'tests/fixtures/expected_clean_data.csv'

# Loại bỏ file đầu ra sau khi test để đảm bảo tính độc lập của test case
def tearDownModule():
    """Chạy sau khi tất cả test hoàn tất để dọn dẹp."""
    if os.path.exists(PROCESSED_DATA_PATH):
        os.remove(PROCESSED_DATA_PATH)

class TestETLPipelineIntegration(unittest.TestCase):
    
    def setUp(self):
        """Thiết lập: Đảm bảo file đầu ra cũ được xóa trước mỗi test."""
        if os.path.exists(PROCESSED_DATA_PATH):
            os.remove(PROCESSED_DATA_PATH)
        if os.path.exists(RAW_DATA_PATH):
            os.remove(RAW_DATA_PATH)

    @requests_mock.Mocker()
    # Mocking toàn bộ các hàm gọi bên ngoài
    def test_full_pipeline_success(self, m):
        """Kiểm tra: Toàn bộ luồng E->T->L hoạt động trơn tru."""

        # --- GIAI ĐOẠN 1: Chuẩn bị Mock Data cho Extract ---
        with open(FIXTURE_PATH, 'r', encoding='utf-8') as f:
            mock_data = json.load(f)
        
        # Giả lập phản hồi thành công từ API
        m.get(YOUTUBE_API_URL, json=mock_data, status_code=200)

        # --- GIAI ĐOẠN 2: Thực thi Pipeline ---

        # 1. Extract (Chạy E, dữ liệu sẽ được Mock và lưu vào Staging)
        extract_channel_stats() 
        self.assertTrue(os.path.exists(RAW_DATA_PATH), "Extract thất bại: Không tạo file Staging.")

        # 2. Transform (Chạy T, đọc từ Staging và chuyển đổi)
        transformed_data = run_transform_pipeline()
        self.assertIsNotNone(transformed_data, "Transform thất bại: Dữ liệu bị None.")
        
        # 3. Load (Chạy L, tải vào đích CSV)
        load_to_csv(transformed_data, PROCESSED_DATA_PATH, if_exists='replace')
        self.assertTrue(os.path.exists(PROCESSED_DATA_PATH), "Load thất bại: Không tạo file đích CSV.")

        # --- GIAI ĐOẠN 3: Xác nhận Dữ liệu Cuối cùng (Schema and Data Quality) ---

        # Đọc kết quả thực tế
        actual_df = pd.read_csv(PROCESSED_DATA_PATH)

        # Kiểm tra Số cột và Tên cột (Schema Validation)
        expected_columns = ['channel_id', 'channel_title', 'view_count', 'subscriber_count', 'video_count', 'extraction_date', 'channel_tier']
        self.assertListEqual(list(actual_df.columns), expected_columns, "Lỗi Schema: Tên cột không khớp.")

        # Kiểm tra logic nghiệp vụ (Kiểm tra Data Quality cơ bản)
        self.assertEqual(actual_df['channel_tier'].iloc[0], 'Gold', "Lỗi Nghiệp vụ: Phân loại kênh không đúng.")
        self.assertIsInstance(actual_df['view_count'].iloc[0], int, "Lỗi Kiểu dữ liệu: view_count không phải integer.")

# Lưu ý: Cần đảm bảo rằng các file fixture (raw_youtube_data.json) và 
# thư viện pandas, requests-mock đã được cài đặt.