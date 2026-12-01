import json
import socket
import sys
from pathlib import Path
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from visual_theater import build_speech_button_html, render_pair_theater_html

st.set_page_config(
    page_title="社長のための財務判断ラボ（実在企業6社）",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="auto",
)

# スマホ・タブレットでも見やすいレスポンシブCSS
st.markdown(
    """
    <style>
      .block-container {
        padding-top: 1.2rem;
        padding-bottom: 2rem;
        padding-left: 1rem;
        padding-right: 1rem;
      }
      @media (max-width: 768px) {
        .block-container {
          padding-top: 0.8rem;
          padding-left: 0.7rem;
          padding-right: 0.7rem;
        }
        h1 { font-size: 1.45rem !important; }
        h2 { font-size: 1.2rem !important; }
        h3 { font-size: 1.05rem !important; }
        .stButton > button {
          width: 100%;
          min-height: 44px;
          font-size: 1rem;
        }
      }
    </style>
    """,
    unsafe_allow_html=True,
)

BASE_DIR = Path(__file__).resolve().parent
JSON_PATH = BASE_DIR / "data" / "financial_study_data.json"
CSV_PATH = BASE_DIR / "data" / "financial_study_data.csv"


@st.cache_data
def load_data(json_mtime: float, csv_mtime: float):
    with open(JSON_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    df = pd.read_csv(CSV_PATH, encoding="utf-8")
    return data, df


def get_lan_ip() -> str:
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "localhost"


def render_timeline_svg(now_text: str, later_text: str, accent: str, bg: str, badge: str) -> str:
    """スマホでも潰れにくいレスポンシブSVGタイムライン"""
    return f"""
    <div style="background:{bg}; border:2px solid {accent}; border-radius:14px; padding:10px 12px; margin:6px 0; font-family:-apple-system, BlinkMacSystemFont, 'Hiragino Sans', sans-serif;">
      <div style="font-size:12px; font-weight:700; color:{accent}; margin-bottom:6px;">{badge}</div>
      <svg viewBox="0 0 640 86" style="width:100%; height:auto; display:block;" xmlns="http://www.w3.org/2000/svg">
        <rect x="6" y="10" width="250" height="64" rx="12" fill="#ffffff" stroke="{accent}" stroke-width="2"/>
        <text x="131" y="30" text-anchor="middle" font-size="11" font-weight="700" fill="{accent}">いま（取引の瞬間）</text>
        <text x="131" y="54" text-anchor="middle" font-size="13" font-weight="700" fill="#1e293b">{now_text}</text>

        <line x1="264" y1="42" x2="366" y2="42" stroke="{accent}" stroke-width="3" stroke-dasharray="6,4"/>
        <polygon points="366,35 380,42 366,49" fill="{accent}"/>
        <text x="320" y="28" text-anchor="middle" font-size="11" font-weight="700" fill="#475569">時間のズレ</text>

        <rect x="384" y="10" width="250" height="64" rx="12" fill="#ffffff" stroke="{accent}" stroke-width="2"/>
        <text x="509" y="30" text-anchor="middle" font-size="11" font-weight="700" fill="{accent}">あとで（将来の精算）</text>
        <text x="509" y="54" text-anchor="middle" font-size="13" font-weight="700" fill="#1e293b">{later_text}</text>
      </svg>
    </div>
    """


def render_detective_chart_svg() -> str:
    """5大ペアを見抜く社長向けフローチャートSVG"""
    return """
    <div style="background:#f8fafc; border:2px solid #cbd5e1; border-radius:16px; padding:12px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Hiragino Sans', sans-serif;">
      <div style="font-size:14px; font-weight:800; color:#0f172a; margin-bottom:8px;">🗺️ 5つの勘定科目ペア 見分け方チャート</div>
      <svg viewBox="0 0 820 270" style="width:100%; height:auto; display:block;" xmlns="http://www.w3.org/2000/svg">
        <rect x="10" y="105" width="150" height="58" rx="12" fill="#0f172a"/>
        <text x="85" y="130" text-anchor="middle" font-size="13" font-weight="700" fill="#ffffff">お金とモノに</text>
        <text x="85" y="149" text-anchor="middle" font-size="13" font-weight="700" fill="#fde047">ズレがある取引</text>

        <line x1="160" y1="134" x2="210" y2="40" stroke="#94a3b8" stroke-width="2.5"/>
        <line x1="160" y1="134" x2="210" y2="95" stroke="#94a3b8" stroke-width="2.5"/>
        <line x1="160" y1="134" x2="210" y2="150" stroke="#94a3b8" stroke-width="2.5"/>
        <line x1="160" y1="134" x2="210" y2="205" stroke="#94a3b8" stroke-width="2.5"/>
        <line x1="160" y1="134" x2="210" y2="248" stroke="#94a3b8" stroke-width="2.5"/>

        <rect x="210" y="16" width="290" height="42" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
        <text x="224" y="42" font-size="13" font-weight="700" fill="#1e3a8a">① 本業の商品・サービスの掛け取引？</text>
        <line x1="500" y1="37" x2="540" y2="37" stroke="#2563eb" stroke-width="2.5"/>
        <rect x="540" y="16" width="268" height="42" rx="10" fill="#2563eb"/>
        <text x="674" y="42" text-anchor="middle" font-size="13" font-weight="700" fill="#ffffff">🛍️ P01：売掛金 ↔ 買掛金</text>

        <rect x="210" y="69" width="290" height="42" rx="10" fill="#f5f3ff" stroke="#7c3aed" stroke-width="2"/>
        <text x="224" y="95" font-size="13" font-weight="700" fill="#4c1d95">② 本業以外の設備・備品などの単発ツケ？</text>
        <line x1="500" y1="90" x2="540" y2="90" stroke="#7c3aed" stroke-width="2.5"/>
        <rect x="540" y="69" width="268" height="42" rx="10" fill="#7c3aed"/>
        <text x="674" y="95" text-anchor="middle" font-size="13" font-weight="700" fill="#ffffff">🪑 P02：未収入金 ↔ 未払金</text>

        <rect x="210" y="122" width="290" height="42" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
        <text x="224" y="148" font-size="13" font-weight="700" fill="#065f46">③ 家賃や給与など時間経過で進む契約？</text>
        <line x1="500" y1="143" x2="540" y2="143" stroke="#059669" stroke-width="2.5"/>
        <rect x="540" y="122" width="268" height="42" rx="10" fill="#059669"/>
        <text x="674" y="148" text-anchor="middle" font-size="13" font-weight="700" fill="#ffffff">⏰ P03：前払費用 ↔ 未払費用</text>

        <rect x="210" y="175" width="290" height="42" rx="10" fill="#fffbeb" stroke="#d97706" stroke-width="2"/>
        <text x="224" y="201" font-size="13" font-weight="700" fill="#78350f">④ 税金など「他人の財布」の一時預かり？</text>
        <line x1="500" y1="196" x2="540" y2="196" stroke="#d97706" stroke-width="2.5"/>
        <rect x="540" y="175" width="268" height="42" rx="10" fill="#d97706"/>
        <text x="674" y="201" text-anchor="middle" font-size="13" font-weight="700" fill="#ffffff">👛 P04：立替金 ↔ 預り金</text>

        <rect x="210" y="226" width="290" height="40" rx="10" fill="#fff1f2" stroke="#e11d48" stroke-width="2"/>
        <text x="224" y="251" font-size="13" font-weight="700" fill="#881337">⑤ 納品・提供より先に現金が動いた？</text>
        <line x1="500" y1="246" x2="540" y2="246" stroke="#e11d48" stroke-width="2.5"/>
        <rect x="540" y="226" width="268" height="40" rx="10" fill="#e11d48"/>
        <text x="674" y="251" text-anchor="middle" font-size="13" font-weight="700" fill="#ffffff">🎫 P05：契約負債／前受金 ↔ 前渡金</text>
      </svg>
    </div>
    """


data, df = load_data(JSON_PATH.stat().st_mtime, CSV_PATH.stat().st_mtime)
pairs_master = {p["pair_id"]: p for p in data["pairs_master"]}
companies = data["companies"]
companies_by_id = {c["company_id"]: c for c in companies}
quizzes = data["quizzes"]
analysis_tasks = data["analysis_tasks"]

if "quiz_answers" not in st.session_state:
    st.session_state.quiz_answers = {}
if "task_notes" not in st.session_state:
    st.session_state.task_notes = {}

MENU_ITEMS = [
    "0. まずはここから！5ペア図解ストーリー",
    "1. 実データ比較（お財布と資金繰り）",
    "2. 6社×5ペア 比較マトリクス",
    "3. 経営判断トレーニング（クイズ）",
    "4. 実データ分析・記述課題ワーク",
    "5. データ台帳（CSV / EDINET枠）",
]

# サイドバー：スコアとスマホ接続ガイド
answered_count = len(st.session_state.quiz_answers)
correct_count = sum(
    1
    for q in quizzes
    if st.session_state.quiz_answers.get(q["id"]) == q["answer_index"]
)
xp = correct_count * 100
if xp >= 800:
    rank = "🏆 財務マスター社長"
elif xp >= 400:
    rank = "💼 資金繰り見極め社長"
else:
    rank = "🌱 財務ステップアップ中"

st.sidebar.title("📊 社長の財務判断ラボ")
st.sidebar.markdown(f"**現在のステージ**: {rank}")
st.sidebar.metric("習得スコア", f"{xp} pt", f"正解 {correct_count} / {len(quizzes)} 問")
st.sidebar.progress(min(xp / (len(quizzes) * 100), 1.0))

lan_ip = get_lan_ip()
with st.sidebar.expander("📱 スマホから開く方法"):
    st.markdown(
        f"Macと同じWi-Fiにつないだスマホのブラウザで、以下を開いてください：\n\n"
        f"**`http://{lan_ip}:8502`**\n\n"
        "※開けない場合は、Macの「システム設定 > ネットワーク > ファイアウォール」を確認してください。"
    )

# スマホでも迷わない上部ナビゲーション
top_col1, top_col2 = st.columns([3, 1])
with top_col1:
    page = st.selectbox("📂 学習メニューを切り替え", MENU_ITEMS)
with top_col2:
    st.caption(f"📱 スマホURL: `http://{lan_ip}:8502`")


# ==========================================
# 画面0：まずはここから！5ペア図解ストーリー
# ==========================================
if page.startswith("0."):
    st.title("🎨 なぜこの科目が必要？社長のための図解ガイド")
    st.markdown(
        "決算書で一番混乱しやすいのは、実はたった **5つのペア** だけです。"
        "どれも **「商品・サービスの動き」と「お金の動き」のタイミングがズレるため** に生まれます。"
    )

    st.html(render_detective_chart_svg())

    st.subheader("📖 5つのペアを実務ストーリーで確認する")
    selected_story = st.radio(
        "見たいペアを選んでください",
        list(pairs_master.keys()),
        format_func=lambda k: f"{pairs_master[k]['emoji']} {k}：{pairs_master[k]['nickname']}",
        horizontal=True,
    )

    p = pairs_master[selected_story]
    with st.container(border=True):
        st.markdown(f"## {p['emoji']} {p['pair_id']}：{p['pair_name']}")
        components.html(render_pair_theater_html(selected_story), height=520, scrolling=True)
        st.info(f"💡 **なぜこの事象が起きるのか（日常・ビジネスの仕組み）**\n\n{p['why_simple']}")

        c1, c2 = st.columns(2)
        with c1:
            st.html(
                render_timeline_svg(
                    p["timeline_asset_now"],
                    p["timeline_asset_later"],
                    p["color"],
                    p["bg"],
                    f"🟦 資産側：{p['asset_short']}",
                )
            )
        with c2:
            st.html(
                render_timeline_svg(
                    p["timeline_liab_now"],
                    p["timeline_liab_later"],
                    "#dc2626",
                    "#fef2f2",
                    f"🟥 負債側：{p['liability_short']}",
                )
            )

        st.success(f"💼 **社長の経営判断ポイント**: {p['ceo_takeaway']}")
        st.warning(f"⚠️ **税理士・銀行と話すときの注意点**: {p['common_confusion']}")


# ==========================================
# 画面1：実データ比較（お財布と資金繰り）
# ==========================================
elif page.startswith("1."):
    st.title("📈 実在企業6社の「資金繰り構造」を比べる")
    st.markdown(
        "同じ「売掛金（あと払い）」でも、**業種によって手元にお金が残るスピードがまったく異なります。**"
        "実在する上場企業・大手6社の決算データで比べてみましょう。"
    )

    st.subheader("👛 100円売ったら、いくら「あと払い（売掛金）」になる？")
    st.caption("数値が小さいほど「すぐ現金が入る商売」、大きいほど「入金待ちの運転資金が必要な商売」です。")

    wallet_html = '<div style="display:grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap:10px; margin-bottom:16px; font-family:-apple-system, sans-serif;">'
    for c in companies:
        m = c["real_metrics"]
        pct = m["receivables_ratio_pct"]
        bar_w = min(pct * 3, 100)
        color = "#2563eb" if pct > 20 else ("#059669" if pct > 5 else "#e11d48")
        wallet_html += f"""
        <div style="background:#ffffff; border:1px solid #e2e8f0; border-radius:12px; padding:12px 14px; box-shadow:0 1px 2px rgba(0,0,0,0.04);">
          <div style="font-weight:800; font-size:15px; color:#0f172a;">{c['short_name']} <span style="font-size:12px; color:#64748b;">({c['industry']})</span></div>
          <div style="font-size:21px; font-weight:800; color:{color}; margin:4px 0;">約 {pct:.1f}円 <span style="font-size:12px; color:#475569; font-weight:500;">/ 100円中（回収約{m['dso_days']}日）</span></div>
          <div style="background:#f1f5f9; border-radius:999px; height:10px; overflow:hidden;">
            <div style="background:{color}; width:{bar_w}%; height:100%;"></div>
          </div>
        </div>
        """
    wallet_html += "</div>"
    st.html(wallet_html)

    rows = []
    for c in companies:
        m = c["real_metrics"]
        rows.append(
            {
                "企業名": c["short_name"],
                "業種": c["industry"],
                "会計基準": c["accounting_std"],
                "参照決算期": c["fiscal_year"],
                "売上高/売上収益 (百万円)": m["revenue_m_yen"],
                "売掛金・営業債権 (百万円)": m["receivables_m_yen"],
                "売上債権比率 (%)": m["receivables_ratio_pct"],
                "回収回転期間 (日)": m["dso_days"],
                "買掛金・営業債務 (百万円)": m["payables_m_yen"]
                if m["payables_m_yen"] is not None
                else None,
                "営業債務比率 (%)": m["payables_ratio_pct"]
                if m["payables_ratio_pct"] is not None
                else None,
            }
        )
    metrics_df = pd.DataFrame(rows)

    st.subheader("6社 実数値サマリー表")
    st.dataframe(
        metrics_df.style.format(
            {
                "売上高/売上収益 (百万円)": "{:,.0f}",
                "売掛金・営業債権 (百万円)": "{:,.0f}",
                "売上債権比率 (%)": "{:.1f}%",
                "回収回転期間 (日)": "{:.0f}日",
                "買掛金・営業債務 (百万円)": lambda x: f"{x:,.0f}" if pd.notnull(x) else "合算表示",
                "営業債務比率 (%)": lambda x: f"{x:.1f}%" if pd.notnull(x) else "-",
            }
        ),
        width="stretch",
        hide_index=True,
    )

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("売ってから現金が届くまでの日数")
        chart_dso = metrics_df.set_index("企業名")[["回収回転期間 (日)"]]
        st.bar_chart(chart_dso, color="#2563eb")

    with col2:
        st.subheader("入金待ち（債権） vs 支払待ち（債務）")
        chart_ratio = metrics_df.set_index("企業名")[
            ["売上債権比率 (%)", "営業債務比率 (%)"]
        ]
        st.bar_chart(chart_ratio)

    st.subheader("🔍 有価証券報告書（EDINET実データ）の注目科目ハイライト")
    for c in companies:
        with st.container(border=True):
            st.markdown(f"**{c['company_name']}（{c['ticker']}）** ｜ {c['fiscal_year']} ｜ `{c['edinet_doc_id']}`")
            st.caption(c["business_model"])
            st.info(c["real_metrics"]["notes"])


# ==========================================
# 画面2：6社×5ペア 比較マトリクス
# ==========================================
elif page.startswith("2."):
    st.title("🧩 6社 × 5ペア 比較マトリクス")
    st.markdown(
        "5つのペアを切り替えて、**実際のビジネスでどの取引がどの科目になるか**を6社横並びで確認できます。"
    )

    selected_pair = st.radio(
        "比較する科目ペアを選択",
        list(pairs_master.keys()),
        format_func=lambda k: f"{pairs_master[k]['emoji']} {k}：{pairs_master[k]['nickname']}",
        horizontal=True,
    )

    p_info = pairs_master[selected_pair]
    with st.container(border=True):
        st.markdown(f"### {p_info['emoji']} {p_info['pair_id']}：{p_info['pair_name']}")
        st.info(f"💡 **仕組みの理解**: {p_info['why_simple']}")
        st.success(f"💼 **社長の視点**: {p_info['ceo_takeaway']}")

    filter_std = st.multiselect(
        "会計基準で絞り込み",
        ["IFRS", "JGAAP"],
        default=["IFRS", "JGAAP"],
    )

    filtered_companies = [
        c for c in companies if c["accounting_std"] in filter_std
    ]

    for c in filtered_companies:
        case = c["cases_by_pair"][selected_pair]
        with st.container(border=True):
            header_col1, header_col2 = st.columns([3, 1])
            with header_col1:
                st.markdown(f"#### {c['company_name']} ｜ {c['industry']}")
            with header_col2:
                st.caption(f"{c['accounting_std']} / {c['fiscal_year']}")

            c1, c2 = st.columns(2)
            with c1:
                st.markdown(f"**🟦 資産側：{case['asset_account']}**")
                st.write(case["asset_scenario"])
            with c2:
                st.markdown(f"**🟥 負債側：{case['liability_account']}**")
                st.write(case["liability_scenario"])

            st.caption(f"⏱ **計上タイミング**: {case['timing_rule']}")
            st.error(f"⚠️ **混同注意**: {case['confusion_trap']}")


# ==========================================
# 画面3：経営判断トレーニング（クイズ）
# ==========================================
elif page.startswith("3."):
    st.title("🎯 経営判断トレーニング（実例クイズ）")
    st.markdown(
        "実際の会社で起きる取引を見て、どの科目に分類されるかを判定しましょう。"
        "迷ったら **「🔍 ヒント（タイムライン図解）」** を使ってモノとお金の動きを整理してみてください。"
    )

    col_f1, col_f2, col_f3 = st.columns([2, 2, 1])
    with col_f1:
        level_filter = st.selectbox(
            "難易度を選ぶ",
            ["すべて", "Lv.1 基本", "Lv.2 標準", "Lv.3 混同しやすい"],
        )
    with col_f2:
        company_filter = st.selectbox(
            "企業で絞り込み",
            ["すべて"] + [c["company_name"] for c in companies],
        )
    with col_f3:
        st.write("")
        if st.button("🔄 リセット"):
            st.session_state.quiz_answers = {}
            st.rerun()

    target_quizzes = []
    for q in quizzes:
        lvl_ok = (
            level_filter == "すべて"
            or (level_filter.startswith("Lv.1") and q["level"] == 1)
            or (level_filter.startswith("Lv.2") and q["level"] == 2)
            or (level_filter.startswith("Lv.3") and q["level"] == 3)
        )
        comp_ok = (
            company_filter == "すべて"
            or companies_by_id[q["company_id"]]["company_name"] == company_filter
        )
        if lvl_ok and comp_ok:
            target_quizzes.append(q)

    for idx, q in enumerate(target_quizzes, start=1):
        p_meta = pairs_master[q["pair_id"]]
        stars = "⭐" * q["level"]
        with st.container(border=True):
            st.markdown(
                f"### {q['scene_emoji']} ケース {idx}：{q['company_name']}（難易度 {stars}）"
            )
            st.markdown(f"#### {q['question']}")
            components.html(
                build_speech_button_html(
                    q["question"],
                    button_label="🔊 問題文を音声で聴く",
                    uid=f"q_{q['id']}",
                ),
                height=52,
            )

            with st.expander("🔍 ヒントを見る（図解タイムライン）"):
                st.write(f"**考えるヒント**: {q['hint']}")
                st.html(
                    render_timeline_svg(
                        q["visual_now"],
                        q["visual_later"],
                        "#0284c7",
                        "#f0f9ff",
                        "🕒 モノとお金の動き",
                    )
                )

            prev_ans = st.session_state.quiz_answers.get(q["id"])
            choice = st.radio(
                "該当する科目を選んでください",
                range(len(q["choices"])),
                index=prev_ans if prev_ans is not None else None,
                format_func=lambda i: q["choices"][i],
                key=f"radio_{q['id']}",
            )

            if st.button("回答を確定する", key=f"btn_{q['id']}"):
                if choice is None:
                    st.warning("選択肢を1つ選んでからボタンを押してください。")
                else:
                    st.session_state.quiz_answers[q["id"]] = choice
                    st.rerun()

            if q["id"] in st.session_state.quiz_answers:
                user_idx = st.session_state.quiz_answers[q["id"]]
                if user_idx == q["answer_index"]:
                    st.success(f"⭕ 正解！ +100 pt（{q['correct_side']}）")
                else:
                    st.error(
                        f"❌ 不正解… 正解は **{q['choices'][q['answer_index']]}** です。"
                    )

                st.html(
                    render_timeline_svg(
                        q["visual_now"],
                        q["visual_later"],
                        p_meta["color"],
                        p_meta["bg"],
                        f"📖 図解：{p_meta['nickname']}",
                    )
                )
                st.info(
                    f"**社長目線の納得ポイント**: {q['kid_explanation']}\n\n"
                    f"**会計の整理**: {q['explanation']}"
                )
                components.html(
                    build_speech_button_html(
                        q["kid_explanation"],
                        button_label="🔊 解説を音声で聴く",
                        uid=f"exp_{q['id']}",
                    ),
                    height=52,
                )


# ==========================================
# 画面4：実データ分析・記述課題ワーク
# ==========================================
elif page.startswith("4."):
    st.title("📝 実データ分析・記述課題ワーク")
    st.markdown(
        "実データを見ながら「なぜ自社や他社の数字がこうなるのか」を自分の言葉で整理してみましょう。"
    )

    for task in analysis_tasks:
        with st.container(border=True):
            st.markdown(f"### {task['title']}（難易度：{task['difficulty']}）")
            target_names = [
                companies_by_id[cid]["short_name"]
                for cid in task["target_companies"]
            ]
            st.caption(f"対象企業：{' / '.join(target_names)}")

            mini_cols = st.columns(len(task["target_companies"]))
            for i, cid in enumerate(task["target_companies"]):
                comp = companies_by_id[cid]
                rm = comp["real_metrics"]
                with mini_cols[i]:
                    st.metric(
                        label=f"{comp['short_name']}（{comp['industry']}）",
                        value=f"回転 {rm['dso_days']}日",
                        delta=f"債権比率 {rm['receivables_ratio_pct']}%",
                    )

            st.write(task["prompt"])

            note = st.text_area(
                "あなたの分析メモ",
                value=st.session_state.task_notes.get(task["task_id"], ""),
                key=f"note_{task['task_id']}",
                height=100,
                placeholder="例：スシローはお客さんがその場で支払うため...",
            )
            st.session_state.task_notes[task["task_id"]] = note

            with st.expander("💡 模範解答・解説を見る"):
                st.write(task["model_answer"])


# ==========================================
# 画面5：データ台帳（CSV / EDINET紐づけ枠）
# ==========================================
else:
    st.title("🗂️ データ台帳（正規化CSV & EDINET紐づけ枠）")
    st.markdown(
        "1行＝「1企業 × 1科目ペア」で正規化された30レコードのデータです。"
        "`edinet_doc_id` と `fiscal_year` を更新することで、今後のEDINET実数値の拡張にも対応できます。"
    )

    col1, col2 = st.columns(2)
    with col1:
        ind_filter = st.multiselect(
            "業種フィルタ",
            df["industry"].unique().tolist(),
            default=df["industry"].unique().tolist(),
        )
    with col2:
        pair_filter = st.multiselect(
            "ペアフィルタ",
            df["pair_id"].unique().tolist(),
            default=df["pair_id"].unique().tolist(),
        )

    filtered_df = df[
        df["industry"].isin(ind_filter) & df["pair_id"].isin(pair_filter)
    ]
    st.dataframe(filtered_df, width="stretch", hide_index=True)

    st.download_button(
        label="📥 絞り込み結果をCSVダウンロード",
        data=filtered_df.to_csv(index=False).encode("utf-8-sig"),
        file_name="financial_study_data_filtered.csv",
        mime="text/csv",
    )
