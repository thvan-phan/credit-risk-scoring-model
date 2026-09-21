"""
=============================================================================
CREDIT RISK SCORING - INTERACTIVE DASHBOARD (STREAMLIT)
=============================================================================
Cách chạy:
    pip install streamlit plotly pandas numpy scikit-learn xgboost joblib
    streamlit run app.py
"""
import os
import json
import joblib
import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from plotly.colors import sample_colorscale

st.set_page_config(page_title="Credit Risk Scoring Dashboard", layout="wide", page_icon="💳")

RISK_COLORS = {'Low Risk': '#2ecc71', 'Medium Risk': '#f39c12', 'High Risk': '#e74c3c'}


# -----------------------------------------------------------------------
# LOAD DỮ LIỆU & MODEL
# -----------------------------------------------------------------------
@st.cache_data
def load_data():
    dashboard_data = pd.read_csv('dashboard_data.csv', index_col=0)
    metrics_summary = pd.read_csv('model_metrics.csv')
    importance_df = pd.read_csv('feature_importance.csv')
    return dashboard_data, metrics_summary, importance_df


@st.cache_resource
def load_model():
    model = joblib.load('xgb_model.pkl')
    scaler = joblib.load('scaler.pkl')
    with open('preprocessing_params.json', 'r', encoding='utf-8') as f:
        params = json.load(f)
    with open('model_features.json', 'r', encoding='utf-8') as f:
        model_features = json.load(f)
    return model, scaler, params, model_features


test_results_df, metrics_summary, importance_df = load_data()
xgb_model, scaler, prep_params, model_features = load_model()

st.title("CREDIT RISK SCORING - DASHBOARD")
st.caption("Dashboard tương tác xây dựng bằng Streamlit + Plotly | Model: XGBoost")

tabs = st.tabs([
    "Tổng quan",
    "Feature Importance",
    "Rủi ro theo Tuổi",
    "Thu nhập vs Nợ",
    "Credit Utilization",
    "Lịch sử trễ hạn",
    "Dự đoán khách hàng mới",
])

# =========================================================================
# TAB 1: TỔNG QUAN MODEL PERFORMANCE
# =========================================================================
with tabs[0]:
    st.subheader("Tổng Quan Model Performance")
    col1, col2 = st.columns(2)

    with col1:
        fig_hist = px.histogram(
            test_results_df, x='Predicted_Probability', nbins=50,
            title='Phân Phối Xác Suất Vỡ Nợ',
            color_discrete_sequence=['steelblue'],
            labels={'Predicted_Probability': 'Xác Suất Vỡ Nợ'},
        )
        st.plotly_chart(fig_hist, use_container_width=True)

    with col2:
        risk_counts = test_results_df['Risk_Level'].value_counts()
        fig_pie = go.Figure(data=[go.Pie(
            labels=risk_counts.index, values=risk_counts.values,
            marker=dict(colors=[RISK_COLORS.get(x, '#95a5a6') for x in risk_counts.index]),
            textinfo='label+percent+value',
        )])
        fig_pie.update_layout(title='Phân Khúc Risk Level')
        st.plotly_chart(fig_pie, use_container_width=True)

    col3, col4 = st.columns(2)
    with col3:
        metrics = metrics_summary['Metric'].tolist()
        fig_bar = go.Figure()
        fig_bar.add_trace(go.Bar(x=metrics, y=metrics_summary['Logistic_Regression'],
                                  name='Logistic Regression', marker_color='#3498db'))
        fig_bar.add_trace(go.Bar(x=metrics, y=metrics_summary['XGBoost'],
                                  name='XGBoost', marker_color='#2c3e50'))
        fig_bar.update_layout(title='So Sánh Performance Models', barmode='group')
        st.plotly_chart(fig_bar, use_container_width=True)

    with col4:
        colors_classification = {
            'True Positive': '#27ae60', 'True Negative': '#16a085',
            'False Positive': '#e67e22', 'False Negative': '#c0392b',
        }
        classification_counts = test_results_df['Classification'].value_counts()
        fig_class = go.Figure(data=[go.Pie(
            labels=classification_counts.index, values=classification_counts.values,
            marker=dict(colors=[colors_classification.get(x, '#95a5a6') for x in classification_counts.index]),
            textinfo='label+percent',
        )])
        fig_class.update_layout(title='Phân Tích Kết Quả Phân Loại')
        st.plotly_chart(fig_class, use_container_width=True)

    # Bộ lọc tương tác thêm: xem lại bảng dữ liệu theo Risk Level đã chọn
    st.markdown("---")
    chosen_risk = st.multiselect(
        "Lọc bảng dữ liệu theo Risk Level:",
        options=list(RISK_COLORS.keys()), default=list(RISK_COLORS.keys())
    )
    st.dataframe(
        test_results_df[test_results_df['Risk_Level'].isin(chosen_risk)].head(200),
        use_container_width=True,
    )

    # ---------------------------------------------------------------
    # 3 BIỂU ĐỒ CHUYÊN SÂU BỔ SUNG (vẽ sẵn bằng Matplotlib/Seaborn,
    # lưu thành PNG trong thư mục Charts/ bởi 2 script phân tích riêng)
    # ---------------------------------------------------------------
    st.markdown("---")
    st.subheader("Biểu Đồ Chuyên Sâu Bổ Sung")

    CHARTS_DIR = "Charts"
    extra_charts = [
        (os.path.join(CHARTS_DIR, "Chart1_Donut_Target.png"),
         "Cơ cấu biến mục tiêu (SeriousDlqin2yrs)"),
        (os.path.join(CHARTS_DIR, "D2_DebtRatio_Chart.png"),
         "Gánh nặng nợ (DebtRatio) theo nhóm tuổi & nợ xấu"),
        (os.path.join(CHARTS_DIR, "D3_PastDue_Chart.png"),
         "Thang bậc rủi ro leo thang theo thời gian quá hạn"),
    ]

    cols_extra = st.columns(3)
    for col_extra, (img_path, caption) in zip(cols_extra, extra_charts):
        with col_extra:
            if os.path.exists(img_path):
                st.image(img_path, caption=caption, use_container_width=True)
            else:
                st.warning(f"Chưa tìm thấy file:\n`{img_path}`")

# =========================================================================
# TAB 2: FEATURE IMPORTANCE
# =========================================================================
with tabs[1]:
    st.subheader("Top 10 Yếu Tố Quan Trọng Nhất (XGBoost Feature Importance)")
    top_10 = importance_df.head(10)
    fig2 = go.Figure(go.Bar(
        y=top_10['Feature'], x=top_10['Importance'], orientation='h',
        marker=dict(color=top_10['Importance'], colorscale='Viridis', showscale=True,
                    colorbar=dict(title="Importance")),
        hovertemplate='<b>%{y}</b><br>Importance: %{x:.4f}<extra></extra>',
    ))
    fig2.update_layout(xaxis_title='Importance Score', yaxis_title='Features', height=600)
    fig2.update_yaxes(autorange="reversed")
    st.plotly_chart(fig2, use_container_width=True)

# =========================================================================
# TAB 3: RỦI RO THEO ĐỘ TUỔI
# =========================================================================
with tabs[2]:
    st.subheader("Phân Tích Rủi Ro Theo Độ Tuổi")
    fig3 = px.box(
        test_results_df, x='Risk_Level', y='age', color='Risk_Level',
        color_discrete_map=RISK_COLORS,
        labels={'age': 'Độ Tuổi', 'Risk_Level': 'Mức Độ Rủi Ro'},
    )
    st.plotly_chart(fig3, use_container_width=True)

# =========================================================================
# TAB 4: THU NHẬP VS TỶ LỆ NỢ
# =========================================================================
with tabs[3]:
    st.subheader("Thu Nhập vs Tỷ Lệ Nợ (Theo Risk Level)")
    sample_for_viz = test_results_df.sample(min(2000, len(test_results_df)), random_state=42)
    fig4 = px.scatter(
        sample_for_viz, x='MonthlyIncome', y='DebtRatio', color='Risk_Level',
        size='Predicted_Probability',
        hover_data={
            'age': True, 'NumberOfOpenCreditLinesAndLoans': True,
            'MonthlyIncome': ':.0f', 'DebtRatio': ':.2f',
            'Predicted_Probability': ':.2%',
        },
        color_discrete_map=RISK_COLORS,
        labels={'MonthlyIncome': 'Thu Nhập Hàng Tháng ($)', 'DebtRatio': 'Tỷ Lệ Nợ/Thu Nhập'},
    )
    st.plotly_chart(fig4, use_container_width=True)

# =========================================================================
# TAB 5: CREDIT UTILIZATION
# =========================================================================
with tabs[4]:
    st.subheader("Phân Phối Tỷ Lệ Sử Dụng Tín Dụng Theo Risk Level")
    fig5 = px.histogram(
        test_results_df, x='RevolvingUtilizationOfUnsecuredLines', color='Risk_Level',
        nbins=50, color_discrete_map=RISK_COLORS, barmode='overlay', opacity=0.7,
        labels={'RevolvingUtilizationOfUnsecuredLines': 'Credit Utilization Ratio'},
    )
    st.plotly_chart(fig5, use_container_width=True)

# =========================================================================
# TAB 6: LỊCH SỬ TRỄ HẠN
# =========================================================================
with tabs[5]:
    st.subheader("Mối Quan Hệ Giữa Lịch Sử Trễ Hạn và Tỷ Lệ Vỡ Nợ")
    past_due_cols = [
        'NumberOfTime30-59DaysPastDueNotWorse',
        'NumberOfTime60-89DaysPastDueNotWorse',
        'NumberOfTimes90DaysLate',
    ]
    fig6 = make_subplots(rows=1, cols=3, subplot_titles=('Trễ 30-59 ngày', 'Trễ 60-89 ngày', 'Trễ 90+ ngày'))
    for idx, col in enumerate(past_due_cols, 1):
        default_rates = test_results_df.groupby(col)['Actual_Default'].mean()

        # Sinh màu theo thang màu (đủ màu cho bao nhiêu cột cũng được, không bị lặp/đen)
        # Tỷ lệ vỡ nợ càng cao -> màu càng đậm/đỏ, càng thấp -> càng xanh
        rate_min, rate_max = default_rates.min(), default_rates.max()
        span = (rate_max - rate_min) or 1.0
        normalized = ((default_rates - rate_min) / span).tolist()
        bar_colors = sample_colorscale('RdYlGn_r', normalized)

        fig6.add_trace(
            go.Bar(
                x=default_rates.index, y=default_rates.values,
                marker_color=bar_colors,
                hovertemplate='Số lần: %{x}<br>Tỷ lệ vỡ nợ: %{y:.2%}<extra></extra>',
            ),
            row=1, col=idx,
        )
        fig6.update_xaxes(title_text="Số lần trễ", row=1, col=idx)
    fig6.update_yaxes(title_text="Tỷ lệ vỡ nợ thực tế", row=1, col=1)
    fig6.update_layout(showlegend=False, height=450)
    st.plotly_chart(fig6, use_container_width=True)

# =========================================================================
# TAB 7 (MỚI): DỰ ĐOÁN TƯƠNG TÁC CHO KHÁCH HÀNG MỚI
# =========================================================================
with tabs[6]:
    st.subheader("🔮 Dự Đoán Rủi Ro Cho Khách Hàng Mới")
    st.write("Nhập thông tin khách hàng bên dưới, mô hình XGBoost sẽ dự đoán xác suất vỡ nợ trong 2 năm tới.")

    with st.form("prediction_form"):
        c1, c2, c3 = st.columns(3)
        with c1:
            age = st.number_input("Tuổi (age)", min_value=18, max_value=100, value=35)
            monthly_income = st.number_input("Thu nhập hàng tháng ($)", min_value=0, value=5000, step=100)
            dependents = st.number_input("Số người phụ thuộc", min_value=0, max_value=20, value=0)
        with c2:
            revolving_util = st.slider("Tỷ lệ sử dụng hạn mức tín dụng xoay vòng", 0.0, 2.0, 0.30, 0.01)
            debt_ratio = st.slider("Tỷ lệ nợ / thu nhập (DebtRatio)", 0.0, 5.0, 0.30, 0.01)
            open_credit_lines = st.number_input("Số khoản tín dụng/vay đang mở", min_value=0, max_value=60, value=8)
        with c3:
            real_estate_loans = st.number_input("Số khoản vay bất động sản", min_value=0, max_value=20, value=1)
            late_30_59 = st.number_input("Số lần trễ hạn 30-59 ngày", min_value=0, max_value=20, value=0)
            late_60_89 = st.number_input("Số lần trễ hạn 60-89 ngày", min_value=0, max_value=20, value=0)
            late_90 = st.number_input("Số lần trễ hạn 90+ ngày", min_value=0, max_value=20, value=0)

        submitted = st.form_submit_button("Dự đoán ngay")

    if submitted:
        raw_input = {
            'RevolvingUtilizationOfUnsecuredLines': revolving_util,
            'age': age,
            'NumberOfTime30-59DaysPastDueNotWorse': late_30_59,
            'DebtRatio': debt_ratio,
            'MonthlyIncome': monthly_income,
            'NumberOfOpenCreditLinesAndLoans': open_credit_lines,
            'NumberOfTimes90DaysLate': late_90,
            'NumberRealEstateLoansOrLines': real_estate_loans,
            'NumberOfTime60-89DaysPastDueNotWorse': late_60_89,
            'NumberOfDependents': dependents,
        }

        # --- Áp dụng ĐÚNG logic tiền xử lý đã dùng lúc huấn luyện ---
        # (dựa trên preprocessing_params.json - Phần 1 của notebook)
        row = dict(raw_input)

        row['age_is_invalid'] = 1 if row['age'] <= 0 else 0
        if row['age'] <= 0:
            row['age'] = prep_params['age_median']

        for col in ['NumberOfTime30-59DaysPastDueNotWorse',
                    'NumberOfTime60-89DaysPastDueNotWorse',
                    'NumberOfTimes90DaysLate']:
            row[f'{col}_was_96_98'] = 1 if row[col] >= 96 else 0
            if row[col] >= 96:
                row[col] = prep_params['past_due_medians'][col]

        row['MonthlyIncome_is_missing'] = 0  # người dùng đã nhập trực tiếp, không thiếu

        for col, cap_val in prep_params['quantile_caps'].items():
            row[col] = float(np.clip(row[col], 0, cap_val))

        # Sắp xếp đúng thứ tự cột như lúc huấn luyện model
        input_df = pd.DataFrame([row])[model_features]

        proba = float(xgb_model.predict_proba(input_df)[0, 1])
        pred_label = int(proba >= 0.5)

        if proba <= 0.3:
            risk_level, color = "Low Risk", "#2ecc71"
        elif proba <= 0.6:
            risk_level, color = "Medium Risk", "#f39c12"
        else:
            risk_level, color = "High Risk", "#e74c3c"

        st.markdown("---")
        col_res1, col_res2 = st.columns([1, 1])

        with col_res1:
            fig_gauge = go.Figure(go.Indicator(
                mode="gauge+number",
                value=proba * 100,
                number={'suffix': '%'},
                title={'text': "Xác Suất Vỡ Nợ"},
                gauge={
                    'axis': {'range': [0, 100]},
                    'bar': {'color': color},
                    'steps': [
                        {'range': [0, 30], 'color': '#d5f5e3'},
                        {'range': [30, 60], 'color': '#fdebd0'},
                        {'range': [60, 100], 'color': '#fadbd8'},
                    ],
                },
            ))
            st.plotly_chart(fig_gauge, use_container_width=True)

        with col_res2:
            st.markdown(f"### Mức độ rủi ro: <span style='color:{color}'>**{risk_level}**</span>",
                        unsafe_allow_html=True)
            st.metric("Xác suất vỡ nợ (2 năm tới)", f"{proba:.2%}")
            verdict = "Có khả năng vỡ nợ cao" if pred_label == 1 else "Khả năng trả nợ tốt"
            st.write(f"**Kết quả phân loại:** {verdict}")
            st.progress(min(int(proba * 100), 100))
            st.caption("Ngưỡng phân loại: Low ≤ 30% < Medium ≤ 60% < High")

st.markdown("---")
st.caption("Nguồn dữ liệu: dashboard_data.csv | Model: XGBoost | Dashboard: Streamlit + Plotly")

