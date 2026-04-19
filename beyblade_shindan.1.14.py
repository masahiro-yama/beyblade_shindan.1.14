import streamlit as st
import random

# ------------------------
# 初期化
# ------------------------
if "step" not in st.session_state:
    st.session_state.step = 0
    st.session_state.answers = []
    st.session_state.questions = []

# ------------------------
# 質問データ
# ------------------------
base_questions = [
    ("やすみじかん、なにしてる？", [
        "A 🏃 はしりまわってあそぶ",
        "B 👀 みんなのようすを見てうごく",
        "C 🧩 すわってしずかにあそぶ",
        "D 🎲 きぶんであそびをかえる"
    ]),
    ("ともだちとけんかしたら？", [
        "A 🔥 すぐいいかえす",
        "B 🧠 いちどきいてからはなす",
        "C 😌 あまり気にしない",
        "D 🤝 あいてにあわせてかえる"
    ]),
    ("ゲームでだいじなのは？", [
        "A ⚡ はやくかつこと",
        "B 🛡 まけないこと",
        "C 🔄 さいごまでやること",
        "D 🎯 あいてにあわせること"
    ]),
    ("しゅくだいはどうする？", [
        "A 💨 いっきにおわらせる",
        "B ✏️ ていねいにやる",
        "C 📅 すこしずつやる",
        "D 🎲 きぶんでやりかたをかえる"
    ]),
    ("あたらしいあそびをするときは？", [
        "A 🚀 とりあえずやってみる",
        "B 📖 ルールを見てからやる",
        "C 🐢 ゆっくりなれていく",
        "D 👥 みんなにあわせる"
    ]),
]

extra_questions = [
    ("ヒーローになるなら？", [
        "A 💥 とにかくこうげき",
        "B 🛡 まもりをかためる",
        "C 🔄 さいごまであきらめない",
        "D ⚡ なんでもできる"
    ])
]

def generate_questions():
    q = base_questions.copy()
    q.append(random.choice(extra_questions))
    random.shuffle(q)
    return q

# ------------------------
# 判定
# ------------------------
def get_result(answers):
    count = {"A":0, "B":0, "C":0, "D":0}
    for a in answers:
        count[a] += 1

    max_score = max(count.values())
    top = [k for k, v in count.items() if v == max_score]

    if len(top) > 1:
        return "バランス"

    return {
        "A": "アタック",
        "B": "ディフェンス",
        "C": "スタミナ",
        "D": "バランス"
    }[top[0]]

# ------------------------
# ベイブレードデータ
# ------------------------
bey_data = {
    "アタック": [
        ("ドランソード", "https://m.media-amazon.com/images/I/6123No2dRdL._AC_SY450_.jpg", "https://www.amazon.co.jp/dp/B0C52R16P1"),
        ("フェニックスウイング", "https://m.media-amazon.com/images/I/715NtHVPy-L._AC_SY450_.jpg", "https://www.amazon.co.jp/dp/B0CMZSRJ3Q")
    ],
    "ディフェンス": [
        ("ナイトフォートレス", "https://m.media-amazon.com/images/I/61N7ksTpjhL._AC_SY450_.jpg", "https://www.amazon.co.jp/dp/B0GMDYS21K"),
        ("レオンクレスト", "https://m.media-amazon.com/images/I/71AMNY-FmqL._AC_SY450_.jpg", "https://www.amazon.co.jp/dp/B0D91K2WMS")
    ],
    "スタミナ": [
        ("ウィザードアーク", "https://m.media-amazon.com/images/I/61qO6OBNzBL._AC_SY450_.jpg", "https://www.amazon.co.jp/dp/B0DWSRHP7J"),
        ("クロックミラージュ", "https://m.media-amazon.com/images/I/61kLEYAvp4L._AC_SY450_.jpg", "https://www.amazon.co.jp/dp/B07XBR36N3")
    ],
    "バランス": [
        ("エンペラーマイト", "https://m.media-amazon.com/images/I/61WEAT7WNKL._AC_SY450_.jpg", "https://www.amazon.co.jp/dp/B0FV6Y4MH4"),
        ("スコーピオスピア", "https://m.media-amazon.com/images/I/712keT+tMML._AC_SY450_.jpg", "https://www.amazon.co.jp/dp/B0F47G3QJT")
    ]
}

# ------------------------
# TOP
# ------------------------
if st.session_state.step == 0:
    st.title("🌀 ベイブレードX しんだん")
    st.image("https://beyblade.takaratomy.co.jp/beyblade-x/guide/_image/guide_keyvisual.png")

    if st.button("▶ スタート！"):
        st.session_state.questions = generate_questions()
        st.session_state.answers = []
        st.session_state.step = 1
        st.rerun()

# ------------------------
# 質問（★ここに戻る追加）
# ------------------------
elif st.session_state.step <= len(st.session_state.questions):
    q_index = st.session_state.step - 1
    question, options = st.session_state.questions[q_index]

    st.progress(st.session_state.step / len(st.session_state.questions))
    st.subheader(question)

    for opt in options:
        if st.button(opt):
            st.session_state.answers.append(opt[0])
            st.session_state.step += 1
            st.rerun()

    # ✅ 追加：戻るボタン
    if st.session_state.step > 1:
        if st.button("⬅ もどる"):
            st.session_state.step -= 1
            st.session_state.answers.pop()
            st.rerun()

# ------------------------
# 結果
# ------------------------
else:
    result = get_result(st.session_state.answers)

    st.title("🎉 けっか！")
    st.header(f"{result}タイプ！")

    st.write("👇 キミにおすすめのベイブレード！")

    col1, col2 = st.columns(2)
    bey_list = bey_data[result]

    with col1:
        name, img, link = bey_list[0]
        st.image(img)
        st.write(name)
        st.link_button("👉 見てみる", link)

    with col2:
        name, img, link = bey_list[1]
        st.image(img)
        st.write(name)
        st.link_button("👉 見てみる", link)

    if st.button("🔁 もういちどやる"):
        st.session_state.step = 0
        st.rerun()