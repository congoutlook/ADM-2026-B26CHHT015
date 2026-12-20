# Dữ liệu đầu vào

Gói starter bao gồm `data/raw/hour.csv` **dữ liệu mô phỏng, được tạo bằng scripts/generate_data.py** (seed=2026, 17.544 quan sát theo giờ trong 2011-2012). Dữ liệu được thiết kế để chạy thực hành ngoại tuyến và có trường tương tự UCI Bike Sharing; không phải dữ liệu khảo sát thực tế.

Muốn thay bằng dữ liệu thật: truy cập https://archive.ics.uci.edu/dataset/275/bike-sharing-dataset, tải file ZIP và chép `hour.csv` vào `data/raw/hour.csv`; giữ nguyên tên, không chạy generate_data.py --force sau đó. Phải ghi nguồn:
Fanaee-T, H. (2013). Bike Sharing [Dataset]. UCI Machine Learning Repository. DOI: 10.24432/C5W894. License: CC BY 4.0.

File `lake/scale_demo` là dữ liệu bản sao, chỉ để test khả năng xử lý chứ không phải 175.440 quan sát độc lập.

## Cập nhật cho Lab 1
- Nguồn chọn: **phương án A – synthetic**, tạo bằng `scripts/generate_data.py` (seed 2026).
- Nhận từ: gói `ADM_Local_Spark_Starter.zip`; file được tạo ngày 2026-12-06.
- Đường dẫn: `data/raw/hour.csv`
- Số dòng dữ liệu: 17.544 (17.545 dòng kể cả tiêu đề); số cột: 17.
- Giấy phép: dữ liệu mô phỏng do chương trình sinh, không phải dữ liệu quan sát thực; không dùng dữ liệu UCI nên không áp dụng giấy phép của UCI.
- Tạo lại: `python scripts/generate_data.py` (cùng seed cho cùng nội dung; chỉ ghi đè khi dùng `--force`).
- Ngày kiểm tra: 2026-12-19.
- Thay đổi đã thực hiện: không sửa nội dung tệp.
