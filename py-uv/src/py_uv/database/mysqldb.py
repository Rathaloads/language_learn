from py_uv import logger
import pymysql

# mysql://dev:dev@127.0.0.1:3306/language_learn
# mongodb://root:root@127.0.0.1:27017/language_learn?authSource=admin
# redis://:dev@127.0.0.1:6379

mysql_db: pymysql.Connection | None = None

def init_mysql_db(host: str, port: int, user: str, password: str, database: str) -> None:
    global mysql_db
    conn = pymysql.connect(host=host, port=port, user=user, password=password, database=database, charset='utf8mb4')
    mysql_db = conn
    logger.info(f"MySQL database initialized: {host}:{port}/{database}")
    
def close_mysql_db() -> None:
    if mysql_db:
        mysql_db.close()
        mysql_db = None