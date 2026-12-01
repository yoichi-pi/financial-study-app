import html
import json


def build_speech_button_html(text: str, button_label: str = "🔊 解説を読み上げる", uid: str = "sp1") -> str:
    """ブラウザ標準のWeb Speech APIを使った日本語読み上げボタン（PC・スマホ両対応）"""
    safe_text = json.dumps(text, ensure_ascii=False)
    safe_label = html.escape(button_label)
    return f"""
    <div style="font-family:-apple-system, BlinkMacSystemFont, 'Hiragino Sans', sans-serif; display:flex; align-items:center; gap:8px; flex-wrap:wrap; margin:4px 0;">
      <button id="play_{uid}" onclick="toggleSpeak_{uid}()" style="background:#0f172a; color:#ffffff; border:none; border-radius:999px; padding:8px 16px; font-size:13px; font-weight:700; cursor:pointer; display:inline-flex; align-items:center; gap:6px;">
        {safe_label}
      </button>
      <button onclick="stopSpeak_{uid}()" style="background:#e2e8f0; color:#334155; border:none; border-radius:999px; padding:8px 12px; font-size:12px; font-weight:700; cursor:pointer;">
        ⏹ 停止
      </button>
      <select id="rate_{uid}" style="border:1px solid #cbd5e1; border-radius:999px; padding:6px 10px; font-size:12px; background:#ffffff; color:#334155;">
        <option value="0.9">ゆっくり (0.9x)</option>
        <option value="1.05" selected>ふつう (1.05x)</option>
        <option value="1.25">はやめ (1.25x)</option>
      </select>
      <span id="status_{uid}" style="font-size:12px; color:#64748b;"></span>
    </div>
    <script>
      function toggleSpeak_{uid}() {{
        if (!('speechSynthesis' in window)) {{
          document.getElementById('status_{uid}').innerText = '※このブラウザは音声読み上げに非対応です';
          return;
        }}
        window.speechSynthesis.cancel();
        var msg = new SpeechSynthesisUtterance({safe_text});
        msg.lang = 'ja-JP';
        msg.rate = parseFloat(document.getElementById('rate_{uid}').value || '1.05');
        var voices = window.speechSynthesis.getVoices();
        for (var i = 0; i < voices.length; i++) {{
          if (voices[i].lang && voices[i].lang.indexOf('ja') === 0) {{
            msg.voice = voices[i];
            break;
          }}
        }}
        msg.onstart = function() {{
          document.getElementById('status_{uid}').innerText = '🔊 読み上げ中...';
        }};
        msg.onend = function() {{
          document.getElementById('status_{uid}').innerText = '';
        }};
        msg.onerror = function() {{
          document.getElementById('status_{uid}').innerText = '';
        }};
        window.speechSynthesis.speak(msg);
      }}
      function stopSpeak_{uid}() {{
        if ('speechSynthesis' in window) {{
          window.speechSynthesis.cancel();
        }}
        document.getElementById('status_{uid}').innerText = '';
      }}
    </script>
    """


PAIR_EXAMPLES = {
    "P01": {
        "title": "🛍️ P01：売掛金 ↔ 買掛金（本業のツケ）",
        "speech": (
            "P01は、本業のツケである売掛金と買掛金です。"
            "たとえば丸善CHIホールディングスが、大学図書館へ本を100万円分届けたとします。"
            "本は今日渡しましたが、大学からお金が振り込まれるのは翌月末です。"
            "この、本を渡してからお金が届くまでの待ち時間が、売掛金です。"
            "逆に、ライフコーポレーションが卸売業者から魚や野菜を仕入れて、翌月払いにするのが買掛金です。"
            "社長として大切なのは、売掛金の回収が遅れて買掛金の支払いが先に来ると、黒字でも現金が足りなくなるという点です。"
        ),
        "examples": [
            ("📚 売掛金の具体例（丸善CHI）", "大学図書館へ学術書100万円を納品 → 代金は翌月末に入金（実際のBSに176億円・約37日分）"),
            ("🐟 買掛金の具体例（ライフ）", "スーパーで売る生鮮食品416億円分を仕入れ → 翌月払い（現金を先に客から回収するので資金繰りに強い！）"),
            ("🏢 売掛金が大きい例（NEC）", "官公庁向けITシステムを納品後、検収・請求を経て数ヶ月後に回収（実際のBSに7,223億円・約87日分）"),
        ],
        "anim_html": """
        <style>
          @keyframes moveRightP01 {
            0% { transform: translateX(0px); opacity: 0; }
            15% { opacity: 1; }
            45% { transform: translateX(210px); opacity: 1; }
            55% { transform: translateX(210px); opacity: 0; }
            100% { transform: translateX(210px); opacity: 0; }
          }
          @keyframes moveLeftP01 {
            0%, 50% { transform: translateX(210px); opacity: 0; }
            65% { opacity: 1; }
            90% { transform: translateX(0px); opacity: 1; }
            100% { transform: translateX(0px); opacity: 0; }
          }
          @keyframes pulseWaitP01 {
            0%, 35% { opacity: 0.25; }
            48%, 62% { opacity: 1; transform: scale(1.04); }
            85%, 100% { opacity: 0.25; }
          }
          .p01-goods { animation: moveRightP01 5s infinite; }
          .p01-cash  { animation: moveLeftP01 5s infinite; }
          .p01-wait  { animation: pulseWaitP01 5s infinite; transform-origin: center; }
        </style>
        <svg viewBox="0 0 640 175" style="width:100%; height:auto; display:block;" xmlns="http://www.w3.org/2000/svg">
          <rect x="8" y="22" width="140" height="110" rx="14" fill="#eff6ff" stroke="#2563eb" stroke-width="2.5"/>
          <text x="78" y="64" text-anchor="middle" font-size="26">🏢</text>
          <text x="78" y="92" text-anchor="middle" font-size="13" font-weight="800" fill="#1e3a8a">自社（売る側）</text>
          <text x="78" y="112" text-anchor="middle" font-size="11" fill="#475569">例：丸善CHI / NEC</text>

          <rect x="492" y="22" width="140" height="110" rx="14" fill="#f8fafc" stroke="#475569" stroke-width="2.5"/>
          <text x="562" y="64" text-anchor="middle" font-size="26">🏫</text>
          <text x="562" y="92" text-anchor="middle" font-size="13" font-weight="800" fill="#0f172a">取引先（買う側）</text>
          <text x="562" y="112" text-anchor="middle" font-size="11" fill="#475569">例：大学図書館 / 企業</text>

          <line x1="158" y1="52" x2="480" y2="52" stroke="#cbd5e1" stroke-width="3" stroke-dasharray="6,4"/>
          <line x1="158" y1="108" x2="480" y2="108" stroke="#cbd5e1" stroke-width="3" stroke-dasharray="6,4"/>

          <g class="p01-goods">
            <rect x="175" y="26" width="120" height="32" rx="16" fill="#2563eb"/>
            <text x="235" y="47" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">📦 ① 本・商品を納品！</text>
          </g>

          <g class="p01-wait">
            <rect x="210" y="64" width="220" height="28" rx="8" fill="#fef08a" stroke="#ca8a04" stroke-width="1.5"/>
            <text x="320" y="83" text-anchor="middle" font-size="12" font-weight="800" fill="#854d0e">⏳ この待ち時間＝売掛金！</text>
          </g>

          <g class="p01-cash">
            <rect x="175" y="96" width="130" height="32" rx="16" fill="#059669"/>
            <text x="240" y="117" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">💰 ② 翌月末に入金！</text>
          </g>
        </svg>
        """
    },
    "P02": {
        "title": "🪑 P02：未収入金 ↔ 未払金（本業以外の単発ツケ）",
        "speech": (
            "P02は、本業以外の単発のツケである未収入金と未払金です。"
            "スーパーのライフコーポレーションの実データを見てみましょう。"
            "お店で売るお魚や野菜の仕入は買掛金で416億円ですが、店内で使うPOSレジや冷蔵ショーケース、改装工事の未払いは未払金で155億円となっています。"
            "また、レジの売上である売掛金81億円とは別に、メーカーからのリベートやカード会社精算などの未収入金が285億円も計上されています。"
            "本業の原価と、設備や備品の支払いを分けることで、社長はお店の本当の儲けを正しく把握できます。"
        ),
        "examples": [
            ("🛒 未払金の具体例（ライフ）", "店内で使うPOSレジ・冷蔵ケースの購入代金155億円（売る商品ではないので買掛金ではなく未払金！）"),
            ("🛋️ 未払金の具体例（ニトリHD）", "新店舗の内装工事や物流設備・広告費の未払い285億円（家具の仕入は買掛金397億円）"),
            ("💳 未収入金の具体例（ライフ）", "メーカーからの確定リベートやテナント精算などの未回収285億円（レジ売上とは別枠）"),
        ],
        "anim_html": """
        <style>
          @keyframes dropLeftP02 {
            0% { transform: translateY(-28px); opacity: 0; }
            25%, 75% { transform: translateY(0px); opacity: 1; }
            100% { transform: translateY(0px); opacity: 0.3; }
          }
          @keyframes dropRightP02 {
            0%, 20% { transform: translateY(-28px); opacity: 0; }
            45%, 85% { transform: translateY(0px); opacity: 1; }
            100% { transform: translateY(0px); opacity: 0.3; }
          }
          .p02-l { animation: dropLeftP02 4.5s infinite; }
          .p02-r { animation: dropRightP02 4.5s infinite; }
        </style>
        <svg viewBox="0 0 640 175" style="width:100%; height:auto; display:block;" xmlns="http://www.w3.org/2000/svg">
          <rect x="20" y="16" width="275" height="145" rx="14" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
          <text x="157" y="42" text-anchor="middle" font-size="13" font-weight="800" fill="#1e3a8a">🛍️ 本業の仕入箱（買掛金）</text>
          <text x="157" y="60" text-anchor="middle" font-size="11" fill="#475569">お客さんに売る商品そのもの</text>
          <g class="p02-l">
            <rect x="48" y="76" width="218" height="66" rx="10" fill="#ffffff" stroke="#2563eb" stroke-width="2"/>
            <text x="157" y="103" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">🐟 お肉・お魚・野菜</text>
            <text x="157" y="126" text-anchor="middle" font-size="12" font-weight="700" fill="#2563eb">ライフ実データ：416億円</text>
          </g>

          <rect x="345" y="16" width="275" height="145" rx="14" fill="#f5f3ff" stroke="#7c3aed" stroke-width="2.5"/>
          <text x="482" y="42" text-anchor="middle" font-size="13" font-weight="800" fill="#4c1d95">🪑 本業以外の箱（未払金）</text>
          <text x="482" y="60" text-anchor="middle" font-size="11" fill="#475569">お店で使う道具・設備・経費</text>
          <g class="p02-r">
            <rect x="373" y="76" width="218" height="66" rx="10" fill="#ffffff" stroke="#7c3aed" stroke-width="2"/>
            <text x="482" y="103" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">🖥️ POSレジ・冷蔵庫・改装</text>
            <text x="482" y="126" text-anchor="middle" font-size="12" font-weight="700" fill="#7c3aed">ライフ実データ：155億円</text>
          </g>
        </svg>
        """
    },
    "P03": {
        "title": "⏰ P03：前払費用 ↔ 未払費用（時間経過のズレ）",
        "speech": (
            "P03は、家賃や給与など時間経過のズレを表す前払費用と未払費用です。"
            "たとえば1年分の店舗家賃120万円を4月に一括で支払ったとします。"
            "もし4月に120万円まるごと経費にしてしまうと、4月だけ大赤字に見えてしまいますよね。"
            "そこで、まだ使っていない残り11ヶ月分の110万円を前払費用として資産に置いておき、毎月10万円ずつ経費にします。"
            "逆に、NECの有報では未払費用が2,322億円計上されていますが、これはすでに社員が働いてくれたけれど給料日が来月、という経過分を正しく今月の経費に入れる仕組みです。"
        ),
        "examples": [
            ("🏠 前払費用の具体例（ニトリ・ライフ）", "1年分の店舗家賃120万円を先払い → まだ使っていない残り月数分（110万円）が前払費用"),
            ("💻 未払費用の具体例（NEC）", "決算日までに提供を受けた業務や社員給与の未払い分（実際のBSに2,322億円計上）"),
            ("🍣 未払費用の具体例（スシロー）", "9月21日〜30日のアルバイト勤務分（給料日は10月15日）を9月の経費として見越計上"),
        ],
        "anim_html": """
        <style>
          @keyframes sweepBarP03 {
            0% { width: 30px; }
            50% { width: 280px; }
            100% { width: 30px; }
          }
          .p03-used { animation: sweepBarP03 5s ease-in-out infinite; }
        </style>
        <svg viewBox="0 0 640 165" style="width:100%; height:auto; display:block;" xmlns="http://www.w3.org/2000/svg">
          <rect x="16" y="14" width="608" height="138" rx="14" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>
          <text x="320" y="38" text-anchor="middle" font-size="13" font-weight="800" fill="#065f46">📅 1年分の家賃（120万円）を最初に一括で払った場合</text>

          <rect x="40" y="54" width="560" height="36" rx="10" fill="#bbf7d0" stroke="#059669" stroke-width="2"/>
          <rect x="40" y="54" width="180" height="36" rx="10" fill="#059669" class="p03-used"/>

          <text x="150" y="112" text-anchor="middle" font-size="12" font-weight="700" fill="#065f46">✅ すでに過ぎた時間 ＝ 今月の費用</text>
          <text x="455" y="112" text-anchor="middle" font-size="12" font-weight="700" fill="#047857">⏳ まだ使ってない未来分 ＝ 前払費用！</text>
          <text x="320" y="136" text-anchor="middle" font-size="11" fill="#475569">逆に「もう働いてもらったけど給料日が来月」の経過分が【未払費用】</text>
        </svg>
        """
    },
    "P04": {
        "title": "👛 P04：立替金 ↔ 預り金（他人の財布）",
        "speech": (
            "P04は、他人の財布のお金を一時的に扱う立替金と預り金です。"
            "毎月の給料から天引きする所得税や社会保険料は、会社のお金ではなく、社員から預かって国や年金機構へ代わりに納める預り金です。"
            "社長がこれを通帳に残っている会社の現金と勘違いしてしまうと、納税日に資金が足りなくなる恐れがあります。"
            "また丸善CHIホールディングスの有報では、大学などから委託された購入費用を一時肩代わりした立替金が63億円も計上されています。"
        ),
        "examples": [
            ("🏛️ 預り金の具体例（ユニクロ・全社共通）", "社員の給料から天引きした源泉所得税・社会保険料 → 翌月10日に国へ納めるまで「預り金」"),
            ("📚 立替金の具体例（丸善CHI）", "大学図書館等から委託された輸入関連費用などを一時的に肩代わり（実際のBSに63億円独立表示！）"),
            ("⚠️ ひっかけ注意", "社員が会社の出張費を立て替えた場合、会社から見ると「社員への未払金」になり立替金ではありません"),
        ],
        "anim_html": """
        <style>
          @keyframes coinFlowP04 {
            0% { transform: translateX(0px); opacity: 0; }
            20% { opacity: 1; }
            45% { transform: translateX(185px); opacity: 1; }
            55% { transform: translateX(185px); opacity: 1; }
            85% { transform: translateX(370px); opacity: 1; }
            100% { transform: translateX(370px); opacity: 0; }
          }
          .p04-coin { animation: coinFlowP04 5s infinite; }
        </style>
        <svg viewBox="0 0 640 165" style="width:100%; height:auto; display:block;" xmlns="http://www.w3.org/2000/svg">
          <rect x="16" y="28" width="140" height="106" rx="14" fill="#f8fafc" stroke="#64748b" stroke-width="2"/>
          <text x="86" y="68" text-anchor="middle" font-size="24">👨‍💼</text>
          <text x="86" y="94" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">社員の給料</text>
          <text x="86" y="114" text-anchor="middle" font-size="11" fill="#475569">税金天引き</text>

          <rect x="235" y="18" width="170" height="126" rx="14" fill="#fffbeb" stroke="#d97706" stroke-width="2.5"/>
          <text x="320" y="50" text-anchor="middle" font-size="13" font-weight="800" fill="#92400e">👛 会社の中の</text>
          <text x="320" y="68" text-anchor="middle" font-size="13" font-weight="800" fill="#92400e">「他人の財布」</text>
          <text x="320" y="128" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309">使ってはいけないお金！</text>

          <rect x="484" y="28" width="140" height="106" rx="14" fill="#f8fafc" stroke="#64748b" stroke-width="2"/>
          <text x="554" y="68" text-anchor="middle" font-size="24">🏛️</text>
          <text x="554" y="94" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">国・年金機構</text>
          <text x="554" y="114" text-anchor="middle" font-size="11" fill="#475569">翌月10日に納付</text>

          <g class="p04-coin">
            <rect x="96" y="76" width="90" height="28" rx="14" fill="#d97706"/>
            <text x="141" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">💰 預り金</text>
          </g>
        </svg>
        """
    },
    "P05": {
        "title": "🎫 P05：前受金／契約負債 ↔ 前渡金（先払い・先受け）",
        "speech": (
            "P05は、モノやサービスを渡す前に現金が動く、契約負債・前受金と前渡金です。"
            "スシローでお食事券を買ったとき、お金は先にレジに入りますが、お客さんはまだお寿司を食べていません。"
            "そのため会計上は売上ではなく、これからお寿司を提供する義務、つまり契約負債になります。"
            "NECの有報では契約負債が2,661億円、伊藤忠商事では前受金1,325億円と前渡金1,233億円が計上されています。"
            "借金と違って返す必要のない現金を先に受け取れるため、社長の資金繰りにとっては非常に有利な仕組みです。"
        ),
        "examples": [
            ("🍣 契約負債の具体例（スシロー）", "お食事券やギフト券を先に販売 → お寿司を食べるまでは「契約負債（予約票）」、食べた瞬間に「売上」！"),
            ("💻 契約負債の具体例（NEC）", "大型ITシステム開発の着手金や保守料の先受け（実際のBSに2,661億円計上！）"),
            ("🚢 前渡金・前受金の具体例（伊藤忠商事）", "海外工場への仕入先払い「前渡金 1,233億円」＆ 顧客からの先受け「前受金 1,325億円」"),
        ],
        "anim_html": """
        <style>
          @keyframes cashFirstP05 {
            0% { transform: translateX(210px); opacity: 0; }
            15% { opacity: 1; }
            45% { transform: translateX(0px); opacity: 1; }
            55% { transform: translateX(0px); opacity: 0; }
            100% { transform: translateX(0px); opacity: 0; }
          }
          @keyframes sushiLaterP05 {
            0%, 50% { transform: translateX(0px); opacity: 0; }
            65% { opacity: 1; }
            90% { transform: translateX(210px); opacity: 1; }
            100% { transform: translateX(210px); opacity: 0; }
          }
          @keyframes ticketGlowP05 {
            0%, 35% { opacity: 0.25; }
            48%, 62% { opacity: 1; transform: scale(1.04); }
            85%, 100% { opacity: 0.25; }
          }
          .p05-cash  { animation: cashFirstP05 5s infinite; }
          .p05-sushi { animation: sushiLaterP05 5s infinite; }
          .p05-ticket { animation: ticketGlowP05 5s infinite; transform-origin: center; }
        </style>
        <svg viewBox="0 0 640 175" style="width:100%; height:auto; display:block;" xmlns="http://www.w3.org/2000/svg">
          <rect x="8" y="22" width="140" height="110" rx="14" fill="#fff1f2" stroke="#e11d48" stroke-width="2.5"/>
          <text x="78" y="64" text-anchor="middle" font-size="26">🏪</text>
          <text x="78" y="92" text-anchor="middle" font-size="13" font-weight="800" fill="#881337">自社（お店・NEC）</text>
          <text x="78" y="112" text-anchor="middle" font-size="11" fill="#475569">お金を先に預かる</text>

          <rect x="492" y="22" width="140" height="110" rx="14" fill="#f8fafc" stroke="#475569" stroke-width="2.5"/>
          <text x="562" y="64" text-anchor="middle" font-size="26">🙋</text>
          <text x="562" y="92" text-anchor="middle" font-size="13" font-weight="800" fill="#0f172a">お客さま</text>
          <text x="562" y="112" text-anchor="middle" font-size="11" fill="#475569">お食事券・着手金</text>

          <line x1="158" y1="52" x2="480" y2="52" stroke="#cbd5e1" stroke-width="3" stroke-dasharray="6,4"/>
          <line x1="158" y1="108" x2="480" y2="108" stroke="#cbd5e1" stroke-width="3" stroke-dasharray="6,4"/>

          <g class="p05-cash">
            <rect x="175" y="26" width="140" height="32" rx="16" fill="#059669"/>
            <text x="245" y="47" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">💰 ① 先にお金をもらう！</text>
          </g>

          <g class="p05-ticket">
            <rect x="195" y="64" width="250" height="28" rx="8" fill="#ffe4e6" stroke="#e11d48" stroke-width="1.5"/>
            <text x="320" y="83" text-anchor="middle" font-size="12" font-weight="800" fill="#9f1239">🎫 渡す前＝契約負債（売上の予約票）</text>
          </g>

          <g class="p05-sushi">
            <rect x="175" y="96" width="145" height="32" rx="16" fill="#e11d48"/>
            <text x="247" y="117" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">🍣 ② 提供した瞬間に売上！</text>
          </g>
        </svg>
        """
    },
}


def render_pair_theater_html(pair_id: str) -> str:
    """アニメ図解＋具体例＋読み上げボタンをまとめたインタラクティブHTML"""
    info = PAIR_EXAMPLES[pair_id]
    examples_html = "".join(
        f"""
        <div style="background:#ffffff; border:1px solid #e2e8f0; border-radius:10px; padding:10px 12px; margin-bottom:8px;">
          <div style="font-size:13px; font-weight:800; color:#0f172a; margin-bottom:3px;">{html.escape(title)}</div>
          <div style="font-size:12.5px; color:#334155; line-height:1.5;">{html.escape(desc)}</div>
        </div>
        """
        for title, desc in info["examples"]
    )
    speech_html = build_speech_button_html(
        info["speech"],
        button_label="🔊 この図解を音声で聴く",
        uid=f"pair_{pair_id}",
    )
    return f"""
    <div style="font-family:-apple-system, BlinkMacSystemFont, 'Hiragino Sans', sans-serif; background:#f8fafc; border:1px solid #cbd5e1; border-radius:16px; padding:14px;">
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:8px;">
        <div style="font-size:15px; font-weight:800; color:#0f172a;">🎬 動きで見る！{html.escape(info['title'])}</div>
        {speech_html}
      </div>
      {info['anim_html']}
      <div style="margin-top:10px;">
        <div style="font-size:13px; font-weight:800; color:#1e293b; margin-bottom:6px;">🏢 実在企業の具体例（有価証券報告書より）</div>
        {examples_html}
      </div>
    </div>
    """
