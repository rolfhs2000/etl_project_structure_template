# youtube_etl_project/src/main.py
import logging
from config.settings import LOG_FORMAT, PROCESSED_DATA_PATH
from src.extract.data_extractor import extract_channel_stats
from src.transform.orchestrator import run_transform_pipeline
from src.load.data_loader import load_to_csv

# Cấu hình logging
logging.basicConfig(level=logging.INFO, format=LOG_FORMAT)
logger = logging.getLogger('ETL_Pipeline')

def run_youtube_etl():
    """Chạy toàn bộ pipeline ETL."""
    logger.info("--- BẮT ĐẦU QUY TRÌNH ETL YOUTUBE ---")
    
    # 1. Giai đoạn Extract (Trích xuất và lưu vào Staging)
    # Chúng ta chỉ quan tâm đến việc chạy hàm extract_channel_stats()
    # Dữ liệu sẽ tự động được lưu vào data/raw/
    extract_channel_stats() 
    
    # 2. Giai đoạn Transform (Đọc từ Staging và Chuyển đổi)
    transformed_data = run_transform_pipeline()
    if not transformed_data:
        logger.error("❌ Transform thất bại, dừng pipeline.")
        return
    
    # 3. Giai đoạn Load (Tải vào đích)
    load_to_csv(transformed_data, PROCESSED_DATA_PATH, if_exists='append')
    
    logger.info("--- QUY TRÌNH ETL YOUTUBE HOÀN THÀNH ---")

if __name__ == "__main__":
    run_youtube_etl()