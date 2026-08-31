# PHÂN CÔNG CÔNG VIỆC CỦA 4 THÀNH VIÊN

## Thành viên A - Thùy Vân

**Nhiệm vụ chuyên môn:**
* Tiếp nhận và quản lý dataset Give Me Some Credit.
* Kiểm tra cấu trúc dữ liệu, kiểu dữ liệu, missing values, duplicate và outliers.
* Thực hiện tiền xử lý dữ liệu và thống nhất dataset sử dụng chung cho cả nhóm.
* Xuất file dữ liệu đã xử lý `processed_data.csv`.
* Thực hiện phân tích khám phá dữ liệu (EDA).
* Xây dựng **3 biểu đồ EDA đầu tiên**, kèm tiêu đề, nhãn trục và nhận xét.
* Theo dõi và kiểm tra tính thống nhất của số liệu giữa các thành viên.

**Nhiệm vụ Báo cáo Word:**
* Là người **tạo khung Báo cáo Word ban đầu** theo đúng 9 mục mà giảng viên yêu cầu.
* Viết các phần:
  * **1. Giới thiệu**
  * **2. Dữ liệu**
  * **3. Lớp phân tích 1** – phần EDA do A thực hiện.
* Tạo sẵn format chung: font chữ, Heading, đánh số mục, Caption cho hình/bảng và mục lục.
* Đảm bảo phần **Chỉ định** sau cùng có thể liên kết với các kết quả cụ thể từ các phần phân tích trước.

**Deliverables:**
* `processed_data.csv`
* Notebook/code tiền xử lý + EDA
* 3 biểu đồ EDA đầu tiên
* Phần Word của A
* Khung Word chung của nhóm

---

## Thành viên B - Diệu Hiền 

**Nhiệm vụ chuyên môn:**
* Nhận `processed_data.csv` từ A.
* Xác định biến đầu vào (features) và biến mục tiêu (target).
* Thực hiện **Train/Test Split** và giải thích lý do lựa chọn cách chia.
* Xây dựng ít nhất 2 mô hình:
  * **Baseline:** Logistic Regression.
  * **Advanced Model:** Random Forest / XGBoost hoặc mô hình phù hợp.
* Thực hiện tuning nếu cần.
* Đánh giá và so sánh các mô hình bằng các chỉ số phù hợp như:
  * ROC-AUC
  * Precision
  * Recall
  * F1-score
  * Confusion Matrix
* Tạo các biểu đồ đánh giá mô hình như ROC Curve và Confusion Matrix.
* Ghi lại chính xác các metric cuối cùng để sử dụng trong Word và Slide.

**Nhiệm vụ Báo cáo Word:**
* Viết các phần liên quan đến:
  * **Lớp phân tích 3 – Mô hình dự đoán**
  * Phương pháp Train/Test Split.
  * So sánh các thuật toán.
  * Kết quả đánh giá mô hình.
* Cung cấp bảng metric và nhận xét cho nhóm.

**Deliverables:**
* Notebook/code modeling
* Model Baseline
* Model Advanced
* Bảng đánh giá mô hình
* ROC Curve
* Confusion Matrix
* Phần Word do B phụ trách

---

## Thành viên C -0 Đức Phương

**Nhiệm vụ chuyên môn:**
* Nhận model tốt nhất từ B.
* Thực hiện **Model Explainability** bằng một trong các phương pháp:
  * Feature Importance
  * SHAP
  * Hệ số Logistic Regression
* Xác định các yếu tố có ảnh hưởng lớn đến khả năng khách hàng bị nợ xấu.
* Chuyển kết quả mô hình thành các insight dễ hiểu đối với người sử dụng.
* Xây dựng **Dashboard tương tác** bằng Power BI/Tableau/Python.
* Dashboard cần thể hiện được các thông tin quan trọng phục vụ việc phân tích rủi ro tín dụng.
* Đảm bảo số liệu Dashboard khớp với Notebook.

**Nhiệm vụ Báo cáo Word:**
* Viết:
  * **Lớp phân tích 4 – Diễn giải mô hình**
  * Phần liên quan đến Dashboard.
* Đưa Feature Importance/SHAP vào báo cáo.
* Giải thích ý nghĩa của các biến quan trọng bằng ngôn ngữ dễ hiểu.

**Deliverables:**
* Notebook/code Explainability
* Biểu đồ Feature Importance/SHAP
* Dashboard tương tác
* Link/file Dashboard
* Phần Word do C phụ trách

---

## Thành viên D - Kim Lợi

**Nhiệm vụ chuyên môn:**
* Thực hiện **phân tích trực quan hóa chuyên sâu** dựa trên dataset đã được A xử lý.
* Xây dựng **3 biểu đồ còn lại** để đảm bảo toàn báo cáo có tối thiểu 6 loại biểu đồ khác nhau.
* Các biểu đồ phải đa dạng về loại và phục vụ trực tiếp cho câu hỏi phân tích.
* Kiểm tra tiêu đề, nhãn trục, legend và nhận xét của tất cả biểu đồ.
* Phối hợp với C để đảm bảo biểu đồ trong Dashboard và báo cáo không mâu thuẫn.

**Nhiệm vụ Báo cáo Word:**
* Viết phần phân tích tương ứng với **Lớp phân tích 2**.
* Bổ sung nội dung phân tích từ 3 biểu đồ do D thực hiện.
* Sau khi A, B và C hoàn thành phần Word, D là người **tổng hợp và biên tập cuối cùng**:
  * Đồng nhất font, cỡ chữ và heading.
  * Căn chỉnh hình ảnh và bảng.
  * Đánh số hình/bảng.
  * Kiểm tra mục lục.
  * Kiểm tra lỗi chính tả và trình bày.
  * Kiểm tra sự liên kết giữa các phần, cũng như sự thống nhất về số liệu và nội dung.
  * Không tự ý thay đổi số liệu gốc của các thành viên.

**Nhiệm vụ Slide:**
* Thiết kế và tổng hợp Slide báo cáo.
* Chuyển các kết quả quan trọng từ Word thành nội dung trình bày ngắn gọn.
* Đảm bảo Slide sử dụng đúng số liệu cuối cùng trong Notebook và Word.

**Deliverables:**
* 3 biểu đồ phân tích chuyên sâu
* Phần Word do D phụ trách
* Word bản Final sau khi tổng hợp
* Slide báo cáo bản Final
