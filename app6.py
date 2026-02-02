import streamlit as st
import pandas as pd
from datetime import date, timedelta
import calendar

st.set_page_config(page_title="月齢カレンダー & 健康ログ", page_icon="🌙")

# --- 月齢計算ロジック ---
def get_moon_emoji(d):
    # 基準となる新月の日 (2000年1月6日)
    diff = d - date(2000, 1, 6)
    age = diff.days % 29.53
    if age < 1.8 or age >= 28.2: return "🌑" # 新月
    elif age < 5.5: return "🌒" # 眉月
    elif age < 8.9: return "🌓" # 上弦
    elif age < 12.6: return "🌔" # 十三夜
    elif age < 16.3: return "🌕" # 満月
    elif age < 20.0: return "🌖" # 寝待月
    elif age < 23.6: return "🌗" # 下弦
    else: return "🌘" # 晦

# --- サイドメニュー：月の満ち欠けカレンダー ---
with st.sidebar:
    st.title("🌙 月のカレンダー")
    today = date.today()
    year = st.number_input("年", value=today.year)
    month = st.selectbox("月", list(range(1, 13)), index=today.month-1)
    
    # 指定された月のカレンダーを生成
    cal = calendar.monthcalendar(year, month)
    days = ["月", "火", "水", "木", "金", "土", "日"]
    
    # カレンダーの表示
    st.write(f"### {year}年 {month}月")
    
    # 表形式でカレンダーを表示
    for week in cal:
        cols = st.columns(7)
        for i, day in enumerate(week):
            if day == 0:
                cols[i].write(" ")
            else:
                d = date(year, month, day)
                emoji = get_moon_emoji(d)
                # 今日の日付を強調
                if d == today:
                    cols[i].markdown(f"**{day}**\n{emoji}")
                else:
                    cols[i].markdown(f"{day}\n{emoji}")

# --- メイン画面：健康管理ログ ---
st.title("🏥 健康管理ログ")

# セッション状態の初期化
if 'health_logs' not in st.session_state:
    st.session_state.health_logs = pd.DataFrame(columns=["日付", "薬", "血圧(上)", "歩数"])

# 入力フォーム
with st.form("input_form"):
    col1, col2 = st.columns(2)
    with col1:
        log_date = st.date_input("記録日", today)
        meds = st.checkbox("薬はOK？")
    with col2:
        bp = st.number_input("血圧(上)", value=120)
        steps = st.number_input("歩数", value=0, step=100)
    
    if st.form_submit_button("記録を保存"):
        new_row = pd.DataFrame({"日付": [log_date], "薬": ["✅" if meds else "ー"], "血圧(上)": [bp], "歩数": [steps]})
        st.session_state.health_logs = pd.concat([st.session_state.health_logs, new_row], ignore_index=True)
        st.success("保存完了！")

# 履歴表示
if not st.session_state.health_logs.empty:
    st.subheader("📋 記録一覧")
    st.dataframe(st.session_state.health_logs)

    