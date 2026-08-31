# Credit Scoring: Dự báo rủi ro tín dụng khách hàng

Dự án Xây dựng mô hình chấm điểm tín dụng (Credit Scoring) nhằm hỗ trợ quyết định duyệt hồ sơ vay mới. Đây là bài báo cáo giữa kỳ môn Data Visualization, sử dụng dataset "Give Me Some Credit" trên Kaggle.

## Đội ngũ thực hiện (Nhóm 4)
* **Thành viên A:** Thùy Vân (Trưởng nhóm / Data Engineer)
* **Thành viên B:** Diệu Hiền (Machine Learning Engineer)
* **Thành viên C:** Đức Phương (Explainability & Dashboard)
* **Thành viên D:** Kim Lợi (Visualization Lead)

## Mục tiêu dự án
1. Tiền xử lý dữ liệu chuẩn chỉnh từ tập data gốc có chứa nhiều nhiễu.
2. Trực quan hóa dữ liệu (EDA) để tìm hiểu sâu về đặc điểm của khách hàng có nợ xấu.
3. Xây dựng và so sánh các mô hình Machine Learning (Baseline vs Advanced) để phân loại khách hàng rủi ro.
4. Ứng dụng kỹ thuật diễn giải mô hình (SHAP/Feature Importance) để giải thích kết quả dự đoán.
5. Xây dựng Dashboard báo cáo trực quan cho ban lãnh đạo.

## Cấu trúc Repository (GitHub)
```text
Credit_Scoring_GiveMeSomeCredit/
├── DATA/
│   ├── raw/ (Dữ liệu gốc, không push lên Git)
│   └── processed/ (Dữ liệu đã qua làm sạch)
├── CODE_NOTEBOOK/
│   ├── 01_Cleaning_EDA_A.ipynb
│   ├── 02_Modeling_B.ipynb
│   └── 03_Explainability_C.ipynb
├── TEAM_MANAGEMENT/
│   ├── PHAN_CONG/phancong.md
│   └── Project_Plan_Group4.md 
└── README.md
