# youtube_etl_project/tests/unit/test_extractor.py

import unittest
import json
from unittest.mock import patch
import requests_mock

# Giả định các import cần thiết từ thư mục src và config
from config.settings import YOUTUBE_API_URL, CHANNEL_ID
from src.extract.data_extractor import extract_channel_stats

def load_mock_data():
    """Tải dữ liệu giả lập từ file fixture."""
    fixture_path = 'tests/fixtures/raw_youtube_data.json'
    # Đảm bảo bạn chạy test từ thư mục gốc của dự án
    with open(fixture_path, 'r', encoding='utf-8') as f:
        return json.load(f)

class TestExtractor(unittest.TestCase):
    
    def setUp(self):
        """Thiết lập dữ liệu giả lập trước mỗi lần test."""
        self.mock_api_data = load_mock_data()
        self.expected_item = self.mock_api_data['items'][0]
        
    @requests_mock.Mocker()
    # Mock hàm save_raw_data để không thực sự ghi file khi test
    @patch('src.extract.data_extractor.save_raw_data') 
    def test_01_extract_success_and_save_data(self, mock_save_raw_data, m):
        """Kiểm tra: Gọi API thành công (200) và lưu dữ liệu đúng."""
        
        # Thiết lập giả lập: chặn request và trả về dữ liệu mock
        m.get(YOUTUBE_API_URL, json=self.mock_api_data, status_code=200)
        
        result = extract_channel_stats()
        
        # 1. Xác nhận kết quả trả về đúng dữ liệu trích xuất
        self.assertEqual(result['id'], self.expected_item['id'])
        self.assertIn('statistics', result)
        
        # 2. Xác nhận rằng hàm lưu dữ liệu đã được gọi đúng 1 lần với dữ liệu chính xác
        mock_save_raw_data.assert_called_once_with(self.expected_item)

    @requests_mock.Mocker()
    @patch('src.extract.data_extractor.save_raw_data') 
    def test_02_extract_api_failure(self, mock_save_raw_data, m):
        """Kiểm tra: Xử lý lỗi khi API trả về lỗi (500)."""
        
        # Thiết lập giả lập: trả về lỗi server 500
        m.get(YOUTUBE_API_URL, status_code=500)
        
        result = extract_channel_stats()
        
        # 1. Xác nhận hàm trả về None khi có lỗi HTTP
        self.assertIsNone(result)
        
        # 2. Xác nhận rằng hàm lưu dữ liệu KHÔNG được gọi
        mock_save_raw_data.assert_not_called()