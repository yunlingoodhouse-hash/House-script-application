import streamlit as st
import google.generativeai as genai
import json

# --- 設定頁面資訊 ---
st.set_page_config(
    page_title="房地產阿宥 - 爆紅腳本生成器",
    page_icon="🎬",
    layout="wide"
)

# --- 您的 API Key ---
API_KEY = "AIzaSyClQmQQqWrEEMUq-t7etH_IPd3vv22fyVw"

# --- 品牌與標題 ---
col1, col2 = st.columns([3, 1])
with col1:
    st.title("房地產阿宥 | 爆紅腳本生成器 🎬")
    st.caption("運用科學化流量策略，協助您將流量變現。")
with col2:
    st.markdown("""
    <div style="text-align: right;">
        <a href="https://xn--cesq7h2ygv1v901b.com/" target="_blank" style="text-decoration: none;">
            <button style="background-color:#2563eb;color:white;border:none;padding:10px 20px;border-radius:5px;cursor:pointer;font-weight:bold;">
                🏠 買賣房找阿宥
            </button>
        </a>
        <br>
        <span style="font-size:14px;color:gray;">專線: 0906-707-964</span>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# --- 選項定義 ---
INDUSTRIES = {
    "real_estate": "🏠 房地產與豪宅銷售",
    "legal_finance": "⚖️ 專業服務 (律師、會計、顧問)",
    "medical": "🩺 醫療與健康 (醫師、牙醫)",
    "trades": "🔧 技術工種 (水電、維修、建築)",
    "manufacturing": "🏭 製造業 & B2B (工廠、機械)",
    "ecommerce": "🛍️ 電商 & 零售 (產品展示)",
    "fitness": "💪 健身 & 教練",
    "general": "🎬 一般 / 內容創作者"
}

TARGET_AUDIENCES = {
    "general_public": "🌏 一般大眾 (泛流量/不分年齡)",
    "gen_z": "⚡ Z 世代 (學生/年輕人) - 節奏快、網路梗",
    "millennials": "💼 千禧世代 (上班族/小資族) - 共鳴感、CP值",
    "parents": "👨‍👩‍👧 父母/家庭客群 - 溫馨、安全、教育",
    "gen_x_seniors": "👓 熟齡/銀髮族 (退休族群) - 清晰、穩重、健康",
    "business_owners": "👔 企業主/高資產人士 - 專業、效率、投報率",
    "investors": "💰 投資客/理財族群 - 數據導向、獲利",
    "beginners": "👶 該領域新手/小白 - 簡單易懂、手把手教學"
}

MODELS = {
    "auto": "🤖 AI 自動選擇 (依據 PDF 策略)",
    "HVC": "🧲 HVC (鉤子-價值-行動) - 通用爆紅架構",
    "PAS": "😟 PAS (問題-煽動-解決) - 專業權威建立",
    "AIDA": "🔥 AIDA (注意-興趣-慾望-行動) - 銷售/導購",
    "BAB": "✨ BAB (之前-之後-橋樑) - 變身/對比",
    "STORY": "📖 故事敘述 - 情感連結"
}

HOOK_STYLES = {
    "auto": "🎯 自動匹配 (依據行業痛點)",
    "negative": "🛑 否定/爭議型 (「停止這樣做！」)",
    "secret": "🤫 秘密揭露型 (「內行不想讓你知道...」)",
    "outcome": "🏆 結果前置型 (Oddly Satisfying)",
    "listicle": "📝 清單指南型 (「3個必備...」)"
}

VIDEO_STYLES = {
    "auto": "📹 自動匹配 (依據內容決定)",
    "educational": "🎓 乾貨教學 / 知識分享",
    "unboxing": "📦 開箱 / 產品實測 (Review)",
    "vlog": "🤳 Vlog / 第一人稱生活紀錄",
    "challenge": "🏆 挑戰 / 實驗 / 街訪",
    "skit": "🎭 情境短劇 / 分飾多角",
    "behind_scenes": "🎬 幕後花絮 (Behind the Scenes)",
    "asmr": "🎧 ASMR / 沉浸式 (PDF 推薦)",
    "cinematic": "🎥 電影感 / B-Roll (PDF 推薦)"
}

# --- 側邊欄輸入 ---
with st.sidebar:
    st.header("⚙️ 腳本設定")
    industry = st.selectbox("1. 行業類別", options=list(INDUSTRIES.keys()), format_func=lambda x: INDUSTRIES[x])
    target_audience = st.selectbox("2. 行銷對象", options=list(TARGET_AUDIENCES.keys()), format_func=lambda x: TARGET_AUDIENCES[x])
    model = st.selectbox("3. 腳本結構", options=list(MODELS.keys()), format_func=lambda x: MODELS[x])
    hook_style = st.selectbox("4. 鉤子風格", options=list(HOOK_STYLES.keys()), format_func=lambda x: HOOK_STYLES[x])
    video_style = st.selectbox("5. 拍攝風格", options=list(VIDEO_STYLES.keys()), format_func=lambda x: VIDEO_STYLES[x])

# --- 主畫面輸入 ---
st.subheader("6. 輸入您的影片主題或產品想法")
topic = st.text_area("請輸入主題...", placeholder="例如：台北市中山區的一間 1500 萬小套房，或是「為什麼刷牙流血不該停止刷牙」", height=150)

generate_btn = st.button("🚀 立即生成 3 個爆紅腳本", type="primary", use_container_width=True)

# --- 生成邏輯 ---
if generate_btn:
    if not API_KEY:
        st.error("錯誤：未設定 API Key")
    elif not topic:
        st.warning("請輸入主題！")
    else:
        try:
            with st.spinner("正在分析演算法與撰寫腳本..."):
                genai.configure(api_key=API_KEY)
                
                system_instruction = f"""
                你是一位專精於 TikTok/Reels/Shorts 演算法的「爆紅短影音腳本專家」。
                請全程使用**繁體中文 (Traditional Chinese, Taiwan)** 進行回應。

                你必須嚴格遵循《全球爆紅短影音腳本結構》PDF 中的方法論：
                1. 核心原則：模式中斷 (Pattern Interruption)、多巴胺迴路。
                2. 行業特定策略：房地產(猜價格)、律師(PAS)、醫療(權威矯正)、技術(ASMR)。
                3. 風格策略：{VIDEO_STYLES[video_style]} 風格的運鏡指導。
                4. 受眾語氣：針對 {TARGET_AUDIENCES[target_audience]} 調整用語。

                **任務**：
                根據用戶輸入，生成 3 個**截然不同**的腳本。
                
                **輸出格式**：
                請直接輸出純 JSON 格式 (Array of Objects)，每個 script object 包含 title, duration, modelUsed, targetAudience, segments (包含 time, visual, audio, psychology)。
                不要使用 Markdown 標記，直接回傳 JSON。
                """

                prompt = f"""
                需求參數：
                - 行業: {INDUSTRIES[industry]}
                - 對象: {TARGET_AUDIENCES[target_audience]}
                - 主題: {topic}
                - 結構: {MODELS[model]}
                - 鉤子: {HOOK_STYLES[hook_style]}
                - 風格: {VIDEO_STYLES[video_style]}

                請生成 3 個 JSON 格式的腳本。
                """

                # 設定生成模型
                model_gen = genai.GenerativeModel(
                    model_name="gemini-2.5-flash",
                    system_instruction=system_instruction,
                    generation_config={"response_mime_type": "application/json"}
                )

                response = model_gen.generate_content(prompt)
                
                # --- 這裡進行了重要的修正 (JSON 容錯處理) ---
                try:
                    data = json.loads(response.text)
                except:
                    # 嘗試清理可能存在的 markdown
                    cleaned_text = response.text.replace("```json", "").replace("```", "")
                    data = json.loads(cleaned_text)

                # 判斷 AI 回傳的是 List 還是 Dict
                final_scripts = []
                if isinstance(data, list):
                    final_scripts = data
                elif isinstance(data, dict):
                    # 有時候 AI 會包在 {"scripts": [...]} 裡面
                    final_scripts = data.get("scripts", [])
                    # 有時候會直接給單一物件，包成 List
                    if not final_scripts and "title" in data:
                        final_scripts = [data]
                
                if not final_scripts:
                    st.error("AI 生成格式不如預期，請再試一次。")
                else:
                    # --- 顯示結果 ---
                    st.success("✅ 生成完成！")
                    
                    for i, script in enumerate(final_scripts):
                        # 再次確認 script 是字典
                        if isinstance(script, dict):
                            title = script.get('title', f'腳本 {i+1}')
                            duration = script.get('duration', '30s')
                            
                            with st.expander(f"策略 #{i+1}: {title} ({duration})", expanded=True):
                                st.markdown(f"**🎯 目標受眾**: {script.get('targetAudience', 'N/A')} | **📐 結構**: {script.get('modelUsed', 'N/A')}")
                                
                                # 建立表格
                                table_md = "| 時間 | 🎥 畫面 (Visual) | 🎙️ 台詞 (Audio) | 🧠 心理學 |\n|---|---|---|---|\n"
                                script_text = f"【{title}】\n\n"
                                
                                for seg in script.get("segments", []):
                                    table_md += f"| {seg.get('time','')} | {seg.get('visual','')} | {seg.get('audio','')} | {seg.get('psychology','')} |\n"
                                    script_text += f"[{seg.get('time','')}] 畫面：{seg.get('visual','')}\n台詞：{seg.get('audio','')}\n(原理：{seg.get('psychology','')})\n\n"
                                
                                st.markdown(table_md)
                                st.text_area("複製純文字腳本", value=script_text, height=150, key=f"copy_{i}")

        except Exception as e:
            st.error(f"發生錯誤：{str(e)}")

# --- 頁尾 ---
st.divider()
st.markdown("""
<div style="text-align: center; color: gray; padding: 20px;">
    <h3>房地產阿宥</h3>
    <p>蒐集全球爆紅短影音腳本結構製作</p>
    <a href="https://xn--cesq7h2ygv1v901b.com/" target="_blank">🌐 房地產阿宥.com</a> | 📞 0906-707-964
</div>
""", unsafe_allow_html=True)
