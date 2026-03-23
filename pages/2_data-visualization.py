import streamlit as st
import pandas as pd
import altair as alt

st.title("📊 데이터 시각화 예제")

st.markdown(
    "이 페이지에서는 CSV 업로드 또는 직접 입력으로 데이터를 받아 즉시 차트를 그립니다."
)

def draw_chart(df, x_col, y_col, chart_type):
    if chart_type == "막대차트":
        return alt.Chart(df).mark_bar().encode(
            x=alt.X(x_col, sort=None),
            y=y_col,
            tooltip=[x_col, y_col],
        )
    if chart_type == "선차트":
        return alt.Chart(df).mark_line(point=True).encode(
            x=x_col,
            y=y_col,
            tooltip=[x_col, y_col],
        )
    if chart_type == "산점도":
        return alt.Chart(df).mark_circle(size=100).encode(
            x=x_col,
            y=y_col,
            tooltip=[x_col, y_col],
        )
    if chart_type == "영역차트":
        return alt.Chart(df).mark_area(opacity=0.6).encode(
            x=x_col,
            y=y_col,
            tooltip=[x_col, y_col],
        )
    return None

with st.expander("1) CSV 파일 업로드 (선택)"):
    uploaded_file = st.file_uploader("CSV 파일을 업로드하세요", type=["csv"])

    if uploaded_file is not None:
        df_uploaded = pd.read_csv(uploaded_file)
        st.subheader("업로드된 데이터")
        st.write(df_uploaded)

        numeric_cols = df_uploaded.select_dtypes(include=["number"]).columns.tolist()
        if len(numeric_cols) < 1:
            st.warning("숫자형 열이 필요합니다. 다른 CSV를 선택해주세요.")
        else:
            x_col = st.selectbox("X 축(카테고리/시간) 선택", df_uploaded.columns, index=0)
            y_col = st.selectbox("Y 축(값) 선택", numeric_cols, index=0)

            chart_type = st.selectbox("차트 유형", ["막대차트", "선차트", "산점도", "영역차트"])
            chart = draw_chart(df_uploaded, x_col, y_col, chart_type)
            if chart is not None:
                st.altair_chart(chart.properties(width=700, height=420), use_container_width=True)

            st.subheader("요약 통계")
            st.write(df_uploaded[[x_col, y_col]].groupby(x_col).agg(["sum", "mean", "min", "max"]).reset_index())

st.write("---")

st.subheader("2) 직접 값 입력")
with st.form("manual_data_form"):
    st.write("카테고리 이름과 값을 입력하세요")
    categories = st.text_area(
        "카테고리 (쉼표로 구분)",
        value="A,B,C"
    )
    values = st.text_area(
        "값 (쉼표로 구분)",
        value="10,20,30"
    )
    chart_type_manual = st.selectbox("차트 유형 선택", ["막대차트", "선차트", "산점도", "영역차트"], key="manual_chart_type")
    submitted = st.form_submit_button("차트 생성")

if submitted:
    try:
        categories_list = [x.strip() for x in categories.split(",") if x.strip()]
        values_list = [float(x.strip()) for x in values.split(",") if x.strip()]

        if len(categories_list) != len(values_list):
            st.error("카테고리 수와 값 수가 같아야 합니다.")
        else:
            df_manual = pd.DataFrame({"Category": categories_list, "Value": values_list})
            st.write(df_manual)

            chart2 = draw_chart(df_manual, "Category", "Value", chart_type_manual)
            if chart2 is not None:
                st.altair_chart(chart2.properties(width=700, height=420), use_container_width=True)

            st.write("#### 통계")
            st.write(df_manual.describe())

            st.write("### 추가 예시: 누적 막대")
            df_manual_sorted = df_manual.sort_values("Category")
            df_manual_sorted["Cumulative"] = df_manual_sorted["Value"].cumsum()
            st.line_chart(df_manual_sorted.set_index("Category")["Cumulative"])

    except Exception as e:
        st.error(f"데이터 파싱 중 오류가 발생했습니다: {e}")

st.write("---")

st.subheader("3) 샘플 데이터 + 히트맵")
sample_data = pd.DataFrame({
    "x": list("ABCDE") * 3,
    "y": [1, 2, 3, 4, 5] * 3,
    "value": [5, 3, 4, 7, 6, 2, 8, 1, 4, 9, 3, 6, 5, 7, 2],
})
st.write(sample_data)

heatmap = alt.Chart(sample_data).mark_rect().encode(
    x="x:O",
    y="y:O",
    color="value:Q",
    tooltip=["x", "y", "value"],
).properties(width=700, height=300)
st.altair_chart(heatmap, use_container_width=True)

st.write("---")
st.write("필요하면 여기에 데이터 필터, 축소/확대, 이상치 모니터링 등을 추가해보세요.")