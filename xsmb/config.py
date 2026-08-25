"""Cấu hình chung: API endpoint, API key và logging."""

import logging

api_key = "sk_live_8ed30a3b1821b674c76e07687f6c1dd820beb0610b2e6a6bbc85aad98995a311"
api_url = "https://xosoapi.online/api/v1/vietnam/draws"
region_name = "Miền Bắc"

def setup_logging(level:str = "INFO") -> None:
    logging.basicConfig(
    level=level.upper(),
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt="%H:%M:%S",
)

#chạy luôn logging tại đây để sang file mới không cần chạy
setup_logging("INFO")