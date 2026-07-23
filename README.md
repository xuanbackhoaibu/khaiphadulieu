# Bài tập lớn Khai phá dữ liệu

Phân tích khám phá dữ liệu doanh số video game từ bộ dữ liệu `vgsales.csv`.

## Mục tiêu

- Đọc và kiểm tra dữ liệu bán game theo nền tảng, năm phát hành, thể loại, nhà phát hành và doanh số theo khu vực.
- Làm sạch dữ liệu thiếu ở các cột `Year`, `Publisher` và loại bỏ dòng trùng lặp.
- Trực quan hóa quan hệ doanh số và xu hướng phát hành game qua các năm.
- Rút ra nhận xét nhanh về thể loại, nền tảng, game bán chạy và năm phát hành nổi bật.

## Công nghệ sử dụng

- Python
- pandas
- matplotlib
- seaborn

## Cấu trúc

```text
.
├── Lab1.py
├── README.md
├── requirements.txt
└── vgsales.csv
```

Sau khi chạy script, các biểu đồ sẽ được lưu vào thư mục `outputs/`.

## Cách chạy

```bash
pip install -r requirements.txt
python Lab1.py
```

## Biểu đồ được tạo

- `na_sales_vs_global_sales.png`: quan hệ doanh thu Bắc Mỹ và doanh thu toàn cầu.
- `top_5_genres.png`: top 5 thể loại game theo số lượng.
- `games_per_year.png`: số lượng game phát hành theo năm.
- `global_sales_distribution_top_genres.png`: phân bố doanh thu toàn cầu của top 5 thể loại.

## Nội dung phân tích

Script in ra:

- Kích thước dữ liệu trước và sau khi làm sạch.
- Thống kê mô tả toàn bộ bộ dữ liệu.
- Số lượng giá trị thiếu theo cột.
- Số lượng dòng trùng lặp.
- Một số nhận xét nhanh về thể loại, nền tảng, game bán chạy và năm phát hành nổi bật.
