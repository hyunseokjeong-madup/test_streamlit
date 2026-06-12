import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Madup Streamlit Demo", page_icon="🧪")

st.title("🧪 Madup Streamlit Demo")
st.caption("테스트용 데모 앱")

# --- Sidebar ---
st.sidebar.header("설정")
num_points = st.sidebar.slider("데이터 포인트 수", 10, 200, 50)
chart_type = st.sidebar.selectbox("차트 종류", ["line", "area", "bar"])

# --- Widgets ---
name = st.text_input("이름을 입력하세요", value="World")
if st.button("인사하기"):
    st.success(f"Hello, {name}! 👋")

col1, col2, col3 = st.columns(3)
col1.metric("Temperature", "23 °C", "1.2 °C")
col2.metric("Humidity", "45 %", "-3 %")
col3.metric("Points", num_points)

# --- Chart ---
st.subheader("샘플 차트")
rng = np.random.default_rng(seed=42)
chart_data = pd.DataFrame(
    rng.standard_normal((num_points, 3)).cumsum(axis=0),
    columns=["A", "B", "C"],
)

if chart_type == "line":
    st.line_chart(chart_data)
elif chart_type == "area":
    st.area_chart(chart_data)
else:
    st.bar_chart(chart_data)

# --- Table ---
st.subheader("샘플 데이터")
st.dataframe(chart_data.describe(), use_container_width=True)
