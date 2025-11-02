# src/transform/orchestrator.py
import logging
from .business_rules.core_transform import transform_data
import json
from config.settings import RAW_DATA_PATH

logger = logging.getLogger('TransformOrchestrator')

def load_data_from_staging():
    """Đọc dữ liệu thô từ Staging Area."""
    try:
        with open(RAW_DATA_PATH, 'r', encoding='utf-8') as f:
            data = json.load(f)
        logger.info(f"✅ Đã đọc dữ liệu thô từ Staging: {RAW_DATA_PATH}")
        return data
    except FileNotFoundError:
        logger.error(f"❌ Không tìm thấy file dữ liệu thô tại: {RAW_DATA_PATH}")
        return None
    except Exception as e:
        logger.error(f"❌ Lỗi khi đọc dữ liệu từ Staging: {e}")
        return None

def run_transform_pipeline():
    """Điều phối toàn bộ quá trình Transform."""
    logger.info("⚙️ Bắt đầu giai đoạn Chuyển đổi (Transform).")
    
    # Bước 1: Đọc dữ liệu từ Staging
    raw_data = load_data_from_staging()
    if not raw_data:
        return None
        
    # Bước 2: Áp dụng các quy tắc chuyển đổi
    transformed_data = transform_data(raw_data)
    
    if transformed_data:
        logger.info("✅ Hoàn thành Chuyển đổi. Dữ liệu sẵn sàng tải.")
    else:
        logger.warning("⚠️ Chuyển đổi thất bại hoặc dữ liệu rỗng.")
        
    return transformed_data