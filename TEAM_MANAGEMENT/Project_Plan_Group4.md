# Kế Hoạch Triển Khai Dự Án: Chấm Điểm Tín Dụng (Credit Scoring)
**Môn học:** Data Visualization  
**Dataset:** Give Me Some Credit (Kaggle)  
**Thời gian thực hiện:** 30/08/2026 - 22/09/2026  
**Quy mô nhóm:** 4 thành viên

**📌 Các Link Quan Trọng Của Nhóm:**
* **Link Google Colab (Code chung):** `https://colab.research.google.com/drive/1O3q3zYYXsLWxWmQjA1OHnDYSSKcYHQOs?authuser=1#scrollTo=uXtBl9Ou5QKs`

* **Link Google Drive (Data & Tài liệu):** `https://drive.google.com/drive/u/1/folders/1ogz0_lNdd3Qtd8z0pcjHj4VnR7rxUXp_`
* **Link Google Sheet (Metric Tracker):** `https://docs.google.com/spreadsheets/d/1iWoGvJXMPfA37IvPdg8vJPgbW5ztoaqY/edit?usp=share_link&ouid=116082134662871598909&rtpof=true&sd=true`

---

## 1. Cấu trúc Google Drive (Dành cho các file lớn và tài liệu chung)
Vì các file Word, Slide, Dashboard và Data gốc rất khó quản lý bằng Git (do dung lượng lớn hoặc là file nhị phân dễ bị lỗi conflict), nhóm sẽ lưu các phần này trên Drive:
```text
[Tên Nhóm]_Credit_Scoring_Drive/
├── DATA/
│   └── raw/ (Chỉ chứa dữ liệu gốc từ Kaggle)
├── DASHBOARD/ (File PowerBI .pbix, Tableau .twbx)
├── REPORT_DOCS/
│   └── Report_Word/ (Bản nháp và bản Final)
├── SLIDES/ (Các phiên bản Slide)
└── TEAM_MANAGEMENT/ (Chứa file Metric_Tracker_Group4.xlsx - Nơi lưu trữ bảng Google Sheet dùng làm "nguồn sự thật duy nhất". File này ghi lại toàn bộ các con số kết quả quan trọng để cả nhóm copy vào Word/Slide/Dashboard, đảm bảo số liệu không bị lệch nhau)
```

## 2. Cấu trúc GitHub / Local Folder (Chỉ chứa Code và Kế hoạch)
Đây là cấu trúc thư mục trên máy tính của bạn và sẽ được đẩy lên GitHub. Lưu ý file `.gitignore` đã được cài đặt để KHÔNG đẩy thư mục `DATA/raw` lên Git:
```text
Credit_Scoring_GiveMeSomeCredit/
├── DATA/
│   ├── raw/ (Bỏ trống hoặc chỉ chứa .gitkeep, data gốc tải về đây nhưng bị ignore)
│   └── processed/ (Dữ liệu sạch, dung lượng nhỏ có thể push)
├── CODE_NOTEBOOK/
│   ├── 01_Cleaning_EDA_A.ipynb
│   ├── 02_Modeling_B.ipynb
│   └── 03_Explainability_C.ipynb
├── TEAM_MANAGEMENT/
│   ├── Project_Plan_Group4.md
│   └── phancong.md
├── .gitignore
└── README.md
```

## 3. Cấu trúc chuẩn cho Google Colab Notebook
Dùng chung 1 notebook hoàn chỉnh hoặc chia thành các phần nhưng phải ghép lại cuối cùng theo đúng luồng sau:
1. **Import thư viện & Thiết lập:** Cài đặt seed để tái lập kết quả.
2. **Tổng quan Dữ liệu (Data Overview):** Load data, `.head()`, `.info()`, `.describe()`.
3. **Tiền xử lý dữ liệu (Data Cleaning & Preprocessing):** Xử lý null, outlier, duplicate.
4. **Phân tích khám phá (EDA):** Tối thiểu 6 loại biểu đồ (Phân phối, Tương quan, Boxplot...). Mỗi biểu đồ phải có comment giải thích, title, trục, legend và 1-2 câu nhận xét.
5. **Chuẩn bị mô hình hóa:** Chia Train/Test split & giải thích lý do (vd: 80/20, stratify do mất cân bằng lớp).
6. **Mô hình hóa (Modeling):** Baseline (Logistic Regression) vs Advanced (XGBoost/Random Forest).
7. **Đánh giá (Evaluation):** Confusion Matrix, ROC-AUC, F1-Score.
8. **Giải thích mô hình (Explainability):** Feature Importance / SHAP values.
9. **Kết luận:** Tổng kết insight ngắn gọn.

---

## 5. Nguyên tắc làm việc & Timeline

### Nguyên tắc làm Báo cáo Word
Báo cáo Word được thực hiện theo **quy trình nối tiếp**, nhưng cả 4 thành viên đều phải đóng góp nội dung:
**A → B → C → D**

* **Giai đoạn 1 – A (Thùy Vân):** Tạo khung Word. Thiết lập format chung. Viết phần Giới thiệu + Dữ liệu + Lớp phân tích 1.
* **Giai đoạn 2 – B (Diệu Hiền):** Nhận kết quả từ A. Thực hiện modeling. Viết phần Lớp phân tích 3 và đưa metric vào Word.
* **Giai đoạn 3 – C (Đức Phương):** Nhận model từ B. Thực hiện Explainability + Dashboard. Viết Lớp phân tích 4.
* **Giai đoạn 4 – D (Kim Lợi):** Thực hiện Lớp phân tích 2. Nhận toàn bộ nội dung A + B + C. Tổng hợp, chỉnh sửa và thiết kế **Word Final + Slide Final**.
* **Giai đoạn 5 – Cả nhóm:** Đọc và kiểm tra chéo toàn bộ báo cáo. Không tự ý thay đổi số liệu người khác. Kiểm tra thống nhất Notebook – Visualization – Dashboard – Word – Slide.

### Nguyên tắc thuyết trình
Không có một Presenter chính.
Mỗi thành viên **trực tiếp trình bày phần mình phụ trách**, cụ thể:
* **A (Thùy Vân):** Giới thiệu + Dữ liệu + EDA.
* **B (Diệu Hiền):** Modeling + Evaluation.
* **C (Đức Phương):** Explainability + Dashboard.
* **D (Kim Lợi):** Visualization + Kết luận/Chỉ định + tổng hợp.
Tất cả thành viên phải nắm được toàn bộ đề tài để có thể trả lời câu hỏi chung của giảng viên.

### Timeline dự án (tham khảo , xong trước nhắn vào zalo để thành viên tiếp theo làm phần của mình)
* **03/09 - 04/09:** Kick-off, lập Drive/GitHub, tải dữ liệu, thống nhất quy chuẩn.
* **05/09 - 07/09:** Xử lý dữ liệu (A), viết outline Báo cáo (A).
* **08/09 - 12/09:** EDA cơ bản (A), Modeling & Evaluation (B).
* **13/09 - 15/09:** SHAP/Feature Importance (C), 3 biểu đồ sâu (D). Xong toàn bộ code.
* **16/09 - 18/09:** Làm Dashboard (C), Ráp khung Báo cáo (A) và chỉnh định dạng Word (D).
* **19/09 - 20/09:** Thiết kế Slide (D), Viết nhận xét vào Word (A, B).
* **21/09:** Trưởng nhóm (A) review toàn bộ, kiểm tra chéo số liệu.
* **22/09:** Nộp bài (Deadline 22h).

---

## 6. Checklist kiểm tra tiến độ (Dành cho Trưởng nhóm)
- [ ] **Báo cáo Word:** Đủ 9 mục (Giới thiệu, Dữ liệu, 4 lớp phân tích, Kết luận, Phân công, TLTK).
- [ ] **Báo cáo Word (Chỉ định):** Có ít nhất 3 con số cụ thể lấy từ 3 phần phân tích trước.
- [ ] **Notebook:** Code chạy mượt từ đầu đến cuối không lỗi, có comment giải thích rõ ràng từng khối code.
- [ ] **Dashboard:** Hoạt động tốt, tương tác được, logic.
- [ ] **Biểu đồ:** Tối thiểu 6 loại khác nhau; CÓ đủ Title, Nhãn trục (X,Y), Legend; CÓ 1-2 câu nhận xét mỗi biểu đồ.
- [ ] **Mô hình hóa:** So sánh rõ ràng 1 Baseline và 1 Advanced.
- [ ] **Data:** Có trình bày rõ tỷ lệ Train/Test và có dòng TEXT giải thích lý do chọn tỷ lệ đó.
- [ ] **Explainability:** Có phần tính Feature Importance hoặc SHAP.

---
## 7. Cách kiểm tra chéo số liệu (Tránh lệch số giữa Word, Slide, Dashboard)
Để giải quyết việc râu ông nọ cắm cằm bà kia:
1. **Tạo 1 file Google Sheet chung:** Tên là `Metric_Tracker_Group4.xlsx`.
2. **Khai báo các con số chốt:** Sau khi phần Code hoàn thành, các thành viên điền kết quả vào file Sheet này (Ví dụ: Tổng số dòng là 150,000; Tỷ lệ nợ xấu là 6.68%; Accuracy Baseline = 92%; Top 1 Feature = 'NumberOfTimes90DaysLate').
3. **Quy tắc tuyệt đối:** Người làm Báo cáo (A, B, C, D), người làm Slide (D), người làm Dashboard (C) **chỉ được phép lấy số liệu từ file Sheet này**.
4. **Ngày 21/09:** Trưởng nhóm A mở song song (1) Google Sheet, (2) Báo cáo Word, (3) Slide, (4) Dashboard để kiểm tra chéo các con số xem có khớp nhau 100% không.
