# youtube_etl_project/tests/unit/test_transform.py

import unittest
from datetime import datetime
from src.transform.business_rules.core_transform import transform_data # Import hàm cần test

class TestTransform(unittest.TestCase):

    def test_01_successful_transformation(self):
        """Kiểm tra: Chuyển đổi thành công và logic số học/kiểu dữ liệu."""
        
        raw_data_input = {
            'id': 'UC_TEST_ID',
            'snippet': {'title': 'VIP Channel'},
            'statistics': {
                'viewCount': '1000000',  # Test chuyển đổi str -> int
                'subscriberCount': '125000', # Test logic phân loại
                'videoCount': '50'
            }
        }
        
        result = transform_data(raw_data_input)
        
        # 1. Xác nhận các trường số học được chuyển đổi thành int
        self.assertIsInstance(result['view_count'], int)
        self.assertEqual(result['view_count'], 1000000)
        
        # 2. Xác nhận logic nghiệp vụ phân loại kênh (>= 100000 subs là 'Gold')
        self.assertEqual(result['channel_tier'], 'Gold')
        
        # 3. Xác nhận trường extraction_date tồn tại và là chuỗi
        self.assertIn('extraction_date', result)
        self.assertIsInstance(result['extraction_date'], str)

    def test_02_handle_missing_statistics(self):
        """Kiểm tra: Xử lý khi thiếu trường statistics hoặc giá trị là None/Empty."""
        
        raw_data_input = {
            'id': 'UC_MISSING_STATS',
            'snippet': {'title': 'Kênh Mới'},
            # Thiếu trường 'statistics'
        }
        
        result = transform_data(raw_data_input)
        
        # Hàm Transform phải gán giá trị mặc định (0)
        self.assertIsNotNone(result)
        self.assertEqual(result['view_count'], 0)
        self.assertEqual(result['subscriber_count'], 0)
        
        # Test logic phân loại (0 subs phải là 'Bronze')
        self.assertEqual(result['channel_tier'], 'Bronze')

    def test_03_handle_invalid_input(self):
        """Kiểm tra: Xử lý đầu vào rỗng (None)."""
        
        result = transform_data(None)
        
        # Kết quả mong muốn là None
        self.assertIsNone(result)