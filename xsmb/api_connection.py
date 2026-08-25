#this code use to connect api
#import the main library
import logging
import requests
from xsmb.config import api_key, api_url, setup_logging

def fetch_all_pages(page: int, limit: int, api_url: str, api_key: str) -> list:
    result2 = []
    for i in range(page): 
    # data from api using params
        headers = {
        "X-API-Key": api_key,
        "Accept": "application/json"    
        }

        query_params = {
            "limit": limit,
            "page":i+1
        }

        try: 
            # Send the GET request
            response = requests.get(api_url, headers = headers, params = query_params)

            # Raise an exception/error for HTTP errors (4xx or 5xx codes)
            response.raise_for_status()

            # Parse and return JSON response,
            # only happen if response give a sucess
            data = response.json()
            result2.append(data)
            logging.info(f"Đã tải thành công trang {i+1}/{page}")
        #except will be executed if try is failed.
        #must type the full path so Python can find it
        except requests.exceptions.HTTPError as http_error:
            logging.error(f"HTTP error occured: {http_error}")
            # 429 Too Many Requests: API đang giới hạn số lượt gọi trong một khoảng thời gian
            # (rate limit) — đây là lỗi rất thường gặp khi gọi API liên tục, không phải bug.
        except Exception as err:
            logging.error(f"Other error occured: {err}")
    return result2

#test function is it run or not
if __name__ == "__main__":
    logging.info("Bắt đầu tiến trình cào dữ liệu API...")
    result2 = fetch_all_pages(5, 100, api_url, api_key)
    logging.info(f"Hoàn thành! Tổng số trang lấy được: {len(result2)}")
