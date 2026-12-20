# ADM 2026 | Four progressive local Spark labs

4 bài thực hành để học viên cao học PTIT chạy offline (sau khi cài phần mềm).

## Thực hiện bài lab 01 (tag `lab01`)

Báo cáo: `reports/lab1/ADM_B26CHHT015_Lab01.pdf`

**Tag:** `lab01`

### Môi trường đã dùng
| Mục | Giá trị |
|---|---|
| Hệ điều hành | Ubuntu 22.04 trong container Docker (Docker Desktop, WSL2), host Windows 11. (Có thể áp dụng trực tiếp trên Ubuntu 22.04) |
| Tài nguyên container | 2 CPU, 6 GB RAM (`docker/docker-compose.yml`) |
| Python | 3.11.x (PPA deadsnakes) |
| Java | OpenJDK 17 (`openjdk-17-jdk`), `JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64` |
| PySpark | 3.5.10, chế độ `local[2]`, không dùng cloud |

Thư mục `ADM_Labs` được mount vào `/ADM_Labs` trong container. `.venv` tạo trong container là bản Linux, không dùng được trên Windows và không đưa lên Git.

### Cài đặt và chạy
Trên Windows (tại thư mục `docker/`):
```powershell
docker compose up -d --build
docker exec -it adm-labs bash
```
Trong container:
```bash
apt-get update
apt-get install -y software-properties-common curl git ca-certificates tzdata procps
add-apt-repository -y ppa:deadsnakes/ppa
apt-get update
apt-get install -y python3.11 python3.11-venv python3.11-dev openjdk-17-jdk
export JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64

cd /ADM_Labs
python3.11 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pip install matplotlib        # dùng cho biểu đồ E1/E2

.venv/bin/python scripts/lab1_smoke.py            # thực hiện smoke test
.venv/bin/python scripts/lab1_explore.py          # thực hiện khảo sát dữ liệu
.venv/bin/python scripts/lab1_e1_parallel.py               # thực hiện E1: local[1] và local[2]
.venv/bin/python scripts/lab1_e2_query.py         # thực hiện E2: truy vấn tự thiết kế
```

### Dữ liệu và giấy phép
Dùng phương án A: `data/raw/hour.csv` là dữ liệu **synthetic** (`scripts/generate_data.py`, seed 2026), 17.544 dòng × 17 cột, năm 2011–2012. Đây là dữ liệu mô phỏng, không áp dụng giấy phép của UCI và không suy rộng thành kết luận về hành vi người dùng thực tế. Chi tiết: `data/PROVENANCE.md`.

### Kết quả
- **Smoke test:** `master = local[2]`, 10.000 dòng, 5 nhóm × 2.000 (`reports/lab1_environment.json`). Sau thay đổi cá nhân: 10 nhóm × 1.000 (`reports/lab1/lab1_environment_10groups.json`); đã khôi phục về 5 nhóm.
- **Khảo sát:** 17.544 dòng × 17 cột; biến mục tiêu `cnt` (= `casual` + `registered`; hai cột này bị loại khỏi đầu vào vì rò rỉ dữ liệu).
- **E1:** với 200 triệu dòng, 4 partition cố định, median 1,91 giây (`local[1]`) và 1,45 giây (`local[2]`), nhanh khoảng 1,31 lần (`reports/lab1/e1_result.json`).
- **E2:** nhu cầu thuê trung bình theo giờ vào ngày làm việc, kết quả kiểm chứng khớp với Python thuần (`reports/lab1/e2_result.csv`).

### Hạn chế
- Dữ liệu là synthetic; các mẫu hình (ví dụ hai đỉnh giờ cao điểm) phản ánh cách sinh dữ liệu.
- E1 chỉ đo 3 lần mỗi cấu hình; kết quả phụ thuộc cấu hình máy và giới hạn của container.

### Nhật ký lỗi
| Lỗi gặp | Nguyên nhân | Cách xử lý |
|---|---|---|
| Không truy cập được Spark UI | | |
| `AssertionError` khi chạy bản 10 nhóm | Mới đổi dòng 10 (`% 10`), chưa đổi dòng 18 (`== 5`) và dòng 19 (`c == 2000`) trong `lab1_smoke.py` | Đổi dòng 18 thành `== 10` và dòng 19 thành `c == 1000` |
| E1 ra tỉ lệ ~0,96 lần khi dùng 20 triệu dòng | Workload quá nhẹ, overhead lớn hơn phần tính toán | Tăng lên 200 triệu dòng để thấy rõ lợi ích của 2 luồng |

### Đóng góp
- **Có sẵn từ Starter:** `common.py`, `lab1_smoke.py` (bản gốc), `generate_data.py`, dữ liệu `hour.csv`, các script Lab 2–4.
- **Tự bổ sung theo hướng dẫn bài lab01:** `lab1_explore.py`, sửa `lab1_smoke.py` sang 10 nhóm rồi khôi phục, cài môi trường, E1, E2.
- **AI hỗ trợ:** code lab1_e1_parallel.py và lab1_e2_query.py và các giải thích về nội dung bài lab.

## Môi trường chuẩn (theo gói Starter)
- Windows 10/11 x64 (PowerShell) hoặc Ubuntu 22.04/24.04.
- Python 3.11 x64, OpenJDK/Temurin 17, RAM >= 8 GB (khuyến nghị 16 GB), trống >= 6 GB.
- PySpark 3.5.10, chế độ `local[2]`; không yêu cầu Docker, Kafka, Hadoop cluster, cloud, GPU.
- Lưu thư mục ở đường dẫn đơn giản, không dấu, ví dụ `C:\ADM_Labs`.

## Windows PowerShell (chạy tại thư mục có README)
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
java -version
.\.venv\Scripts\python.exe scripts\lab1_smoke.py
.\.venv\Scripts\python.exe scripts\generate_data.py
.\.venv\Scripts\python.exe scripts\lab2_batch.py
.\.venv\Scripts\python.exe scripts\lab2_query.py
.\.venv\Scripts\python.exe scripts\lab2_stream.py
.\.venv\Scripts\python.exe scripts\lab3_clean.py
.\.venv\Scripts\python.exe scripts\lab3_validate.py
.\.venv\Scripts\python.exe scripts\lab4_models.py
.\.venv\Scripts\python.exe scripts\lab4_nn.py
.\.venv\Scripts\python.exe scripts\lab4_temporal.py
```

## Ubuntu
```bash
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/lab1_smoke.py
.venv/bin/python scripts/generate_data.py
.venv/bin/python scripts/lab2_batch.py
.venv/bin/python scripts/lab2_query.py
.venv/bin/python scripts/lab2_stream.py
.venv/bin/python scripts/lab3_clean.py
.venv/bin/python scripts/lab3_validate.py
.venv/bin/python scripts/lab4_models.py
.venv/bin/python scripts/lab4_nn.py
.venv/bin/python scripts/lab4_temporal.py
```

Đối với Windows, cần cấu hình `JAVA_HOME` là thư mục JDK 17 (không phải `bin`). Khuyến nghị `java -version` và biến `JAVA_HOME` đều trỏ JDK 17; khởi động lại PowerShell sau khi thay đổi biến hệ thống. Nếu Windows phát sinh lỗi Hadoop native/winutils, thử chạy trong WSL2 Ubuntu, KHÔNG lấy winutils.exe từ nguồn không rõ xuất xứ.

## Dữ liệu và tính minh bạch
- `scripts/generate_data.py` tạo **dữ liệu nhân tạo** theo schema của UCI Bike Sharing với 17.544 quan sát, không truy cập mạng.
- Học viên có thể **thay** `data/raw/hour.csv` bằng dữ liệu thật `hour.csv` của UCI, URL: https://archive.ics.uci.edu/dataset/275/bike-sharing-dataset (CC BY 4.0). Phải nêu dữ liệu thật / mô phỏng trong báo cáo, ghi nguồn.
- `lake/scale_demo` chỉ nhân bản dữ liệu 10 lần để thử nghiệm kỹ thuật; KHÔNG coi là 175 nghìn quan sát độc lập.
- `lab2_stream.py` dùng **file source**; đây là mô phỏng luồng phát sự kiện trên máy local, không phải Kafka production và không chứng minh độ trễ đầu-cuối production.
- **Cảnh báo:** `lab2_stream.py` xóa thư mục `stream/inbox`, `stream/checkpoint`, `lake/stream_bronze` khi chạy lại để có thí nghiệm tái lập. Sao lưu nếu cần.
- `lab3_clean.py` chủ động đưa lỗi vào dữ liệu ở bộ nhớ phục vụ bài tập; dữ liệu đầu vào Bronze không bị sửa.
- `lab4_nn.py` dùng MLP 2 tầng ẩn chạy CPU với scikit-learn, không phải huấn luyện deep learning phân tán.

## Kết quả kiểm tra cơ bản
- `reports/lab1_environment.json`: Spark local; 10.000 bản ghi; 5 nhóm × 2.000.
- `reports/lab2_batch.json`: Bronze bằng số bản ghi CSV; scale_demo = 10 × Bronze.
- `reports/lab2_stream.json`: 4 JSON files; 120 events được Spark tiếp nhận.
- `reports/lab3_quality.json`: thống kê lỗi và số bản ghi Silver.
- `reports/lab4_models.json`: mô hình LR, RF, baseline; RMSE/MAE/R²; tách train/test theo thời gian.
- `reports/lab4_nn.json`: kết quả MLP CPU.
- `reports/lab4_temporal.json`: thống kê dữ liệu động theo năm/tháng.

## Sử dụng trong chấm điểm
Mã nguồn là ví dụ tham chiếu có thể chạy, **không phải đáp án cho điểm tối đa**. Học viên cần giải thích, thực hiện tối thiểu 2 thay đổi được kiểm chứng, kiểm tra đầu ra, phân tích hạn chế và demo được trên máy mình. Xem 4 tài liệu Lab Guide và tài liệu Kế hoạch - Rubric.

## Tài liệu nguồn
1. Đề cương PTIT Advanced Data Mining 2026 (user-provided).
2. Apache Spark 3.5.10: https://spark.apache.org/docs/3.5.10/
3. Spark Structured Streaming: https://spark.apache.org/docs/3.5.10/structured-streaming-programming-guide.html
4. UCI Bike Sharing: https://archive.ics.uci.edu/dataset/275/bike-sharing-dataset — Fanaee-T, H., 2013, DOI:10.24432/C5W894, CC BY 4.0.

## Deep Learning mở rộng tùy chọn — PyTorch CPU

Có thể cài riêng PyTorch CPU, không thay đổi requirements.txt bắt buộc:

```powershell
.\.venv\Scripts\python.exe -m pip install torch --index-url https://download.pytorch.org/whl/cpu
.\.venv\Scripts\python.exe scripts\lab4_torch_optional.py
```

Mô hình minh họa gồm hai hidden layers (32,16), 100 epochs, chạy CPU; kết quả tại `reports/lab4_torch_optional.json`. **Không cần làm phần này để hoàn thành các yêu cầu cốt lõi.**
