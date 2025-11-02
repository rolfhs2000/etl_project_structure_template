# youtube_etl_project/src/utils/db_connector.py

import logging
import os
import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError
# Giả định các hằng số sau đã được định nghĩa trong settings.py
from config.settings import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME, DB_PORT 

logger = logging.getLogger('SQLAlchemyConnector')

class DBConnector:
    """
    Quản lý kết nối, Engine và các thao tác DB bằng SQLAlchemy Core.
    Sử dụng mẫu Singleton để đảm bảo chỉ có một Engine duy nhất được tạo ra.
    """
    _instance = None 

    def __new__(cls):
        """Implement Singleton Pattern."""
        if cls._instance is None:
            cls._instance = super(DBConnector, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:
            return
        
        # 1. Xây dựng URL kết nối
        self.db_url = (
            f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        )
        self.engine = self._create_engine()
        self._initialized = True

    def _create_engine(self):
        """Tạo Engine kết nối với Connection Pooling và Pre-ping."""
        try:
            # pool_pre_ping=True: Kiểm tra kết nối trước khi sử dụng.
            # pool_size=10: Tối đa 10 kết nối được giữ trong pool.
            engine = create_engine(
                self.db_url, 
                pool_pre_ping=True, 
                pool_size=10,
                max_overflow=5 # Cho phép vượt quá pool size 5 kết nối tạm thời
            ) 
            
            # Kiểm tra kết nối ngay lập tức (Health Check)
            with engine.connect() as connection:
                connection.execute(text("SELECT 1"))
            logger.info("✅ SQLAlchemy Engine khởi tạo thành công.")
            return engine
        except SQLAlchemyError as e:
            logger.error(f"❌ Lỗi khởi tạo Engine/Kết nối Database: {e}")
            return None

    # ----------------------------------------------------------------------
    # A. PHƯƠNG THỨC EXTRACT (Đọc)
    # ----------------------------------------------------------------------

    def fetch_data_to_df(self, query: str, params: dict = None) -> pd.DataFrame:
        """Thực hiện truy vấn SELECT và trả về DataFrame (EXTRACT)."""
        if not self.engine: return pd.DataFrame()
        try:
            # Sử dụng pd.read_sql để tối ưu việc đọc dữ liệu hàng loạt vào DataFrame
            df = pd.read_sql(text(query), self.engine, params=params)
            logger.info(f"Đã đọc {len(df)} dòng dữ liệu từ DB nguồn.")
            return df
        except Exception as e:
            logger.error(f"❌ Lỗi khi đọc dữ liệu: {e}")
            return pd.DataFrame()

    # ----------------------------------------------------------------------
    # B. PHƯƠNG THỨC LOAD (Tải)
    # ----------------------------------------------------------------------

    def bulk_load_from_df(self, df: pd.DataFrame, table_name: str, if_exists: str = 'append') -> int:
        """Tải DataFrame vào Database đích (LOAD/Bulk Insert)."""
        if not self.engine or df.empty:
            logger.warning("Không có dữ liệu hoặc Engine không khả dụng cho Bulk Load.")
            return 0
        try:
            # to_sql() sử dụng Connection Pool và Transaction của SQLAlchemy
            df.to_sql(
                table_name, 
                self.engine, 
                if_exists=if_exists, 
                index=False
            )
            row_count = len(df)
            logger.info(f"✅ Bulk Load thành công: {row_count} dòng vào bảng {table_name}.")
            return row_count
        except SQLAlchemyError as e:
            logger.error(f"❌ Lỗi Bulk Load vào bảng {table_name}: {e}")
            return 0
            
    # ----------------------------------------------------------------------
    # C. PHƯƠNG THỨC DML (INSERT/UPDATE/DELETE)
    # ----------------------------------------------------------------------
    
    def execute_dml(self, query: str, params=None):
        """Thực hiện lệnh DML (INSERT/UPDATE/DELETE)."""
        if not self.engine: return 0
        try:
            with self.engine.connect() as connection:
                with connection.begin(): # Giao dịch đảm bảo tính nguyên tố (Atomicity)
                    result = connection.execute(text(query), params)
                    rows_affected = result.rowcount
                logger.info(f"✅ DML thành công. Ảnh hưởng {rows_affected} dòng.")
                return rows_affected
        except SQLAlchemyError as e:
            logger.error(f"❌ Lỗi khi thực hiện DML: {e}")
            return 0
            
    # ----------------------------------------------------------------------
    # D. PHƯƠNG THỨC DDL (Thực thi Schema)
    # ----------------------------------------------------------------------

    def execute_schema_script(self, script_path: str) -> bool:
        """Đọc file SQL (DDL) từ đường dẫn và thực thi."""
        if not self.engine: return False
        if not os.path.exists(script_path):
            logger.error(f"❌ Không tìm thấy script schema tại: {script_path}")
            return False
            
        try:
            # Đọc nội dung file SQL
            with open(script_path, 'r', encoding='utf-8') as f:
                sql_script = f.read()
            
            with self.engine.connect() as connection:
                with connection.begin():
                    # Thực thi script. Chú ý: Cần đảm bảo script không chứa cú pháp 
                    # không tương thích với cách SQLAlchemy và driver thực thi DDL.
                    connection.execute(text(sql_script)) 
            
            logger.info(f"✅ Thực thi schema script '{script_path}' thành công.")
            return True
        except Exception as e:
            logger.error(f"❌ Lỗi khi thực thi schema script: {e}")
            return False