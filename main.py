"""chạy tất cả một lượt các chương trình"""
import logging
import argparse

from xsmb.api_connection import fetch_all_pages
from xsmb.config import api_key, api_url, region_name, setup_logging
from xsmb.storage import save_json, load_json
from xsmb.transform import to_dataFrame, export_csv


def parse_args() -> argparse.Namespace:
    # 1. Khởi tạo bộ phân tích và mô tả chương trình
    parser = argparse.ArgumentParser(description="Lấy kết quả sổ số Miền Bắc qua API")
    
    # 2. Định nghĩa các tham số (Ví dụ mẫu bên dưới)
    parser.add_argument("--page", type=int,default = 5, help="Số trang cần lấy (mặc định: 5)")
    parser.add_argument("--limit", type=int,default = 100, help="Số bản ghi mỗi trang (mặc định: 100)")
    parser.add_argument("--output-json", default="result2.json", help="File JSON đầu ra")
    parser.add_argument("--output-csv", default="xsmb_results.csv", help="File CSV đầu ra")
    parser.add_argument(
        "--log-level", default="INFO", choices=["DEBUG", "INFO", "WARNING", "ERROR"]
    )
    # 3 & 4. Thực thi phân tích và trả về kết quả
    return parser.parse_args()

def main() -> None:
    args = parse_args()
    setup_logging(args.log_level)

    logging.info("Bắt đầu lấy %d trang (limit = %d)", args.page, args.limit)
    result2 = fetch_all_pages(page = args.page, limit = args.limit, api_url = api_url, api_key = api_key)
    logging.info("Hoàn thành lấy %d trang",len(result2))

    save_json(result2 = result2, path = args.output_json)
    logging.info("Đã lưu dữ liệu thô vào %s", args.output_json)
    loaded_data = load_json(path = args.output_json)
    logging.info("Đã load lại %d trang từ %s", len(loaded_data), args.output_json)

    df = to_dataFrame(result2 = loaded_data)
    export_csv(df, args.output_csv)
    logging.info("Đã lưu %d dòng kết quả Miền Bắc vào %s", len(df), args.output_csv)

if __name__ == "__main__":
    main()