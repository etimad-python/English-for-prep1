import streamlit as st
st.markdown("""
    <style>
    /* تكبير خط الاختيارات بجميع صيغ Streamlit */
    div[data-testid="stRadio"] p,
    div[role="radiogroup"] label p,
    label[data-baseweb="radio"] div {
        font-size: 24px !important;
        font-weight: bold !important;
        line-height: 1.8 !important;
    }

    /* ضبط المحاذاة من اليمين لليسار */
    div[data-testid="stRadio"] {
        direction: rtl;
        text-align: right;
    }
    </style>
""", unsafe_allow_html=True)
from PIL import Image
from google import genai

# استدعاء ملفات الوحدات الست للمنهج المصري (الترم الأول)
from unit1E import UNIT_1_DATA
from unit2E import UNIT_2_DATA
from unit3E import UNIT_3_DATA
from unit4E import UNIT_4_DATA
from unit5E import UNIT_5_DATA
from unit6E import UNIT_6_DATA
from storyE import STORY_DATA

st.set_page_config(
    page_title="منصة أ/ اعتماد متولي - اللغة الإنجليزية (أولى إعدادي)",
    page_icon="🇬🇧",
    layout="wide"
)

# ربط الوحدات الست في قائمة المنصة
ALL_UNITS = {
    "Unit 1: Life in a Digital World (متاح مجاناً للتجربة 🎁)": UNIT_1_DATA,
    "Unit 2: Learning to Learn 🔒": UNIT_2_DATA,
    "Unit 3: Role Models 🔒": UNIT_3_DATA,
    "Unit 4: Smart Choices 🔒": UNIT_4_DATA,
    "Unit 5: Future Dreams 🔒": UNIT_5_DATA,
    "Unit 6: Global Citizens 🔒": UNIT_6_DATA
}

# تنسيق الواجهة الاحترافي
st.markdown("""
<style>
    .hero-banner {
        background: linear-gradient(120deg, #0f172a 0%, #1e40af 100%);
        color: #ffffff;
        padding: 30px;
        border-radius: 16px;
        text-align: center;
        margin-bottom: 25px;
        border-bottom: 5px solid #f59e0b;
    }
    .rtl-box {
        direction: rtl;
        text-align: right;
        background-color: #f8fafc;
        padding: 18px;
        border-radius: 12px;
        border-right: 5px solid #1e40af;
        margin-bottom: 15px;
    }
    .ltr-question {
        direction: ltr;
        text-align: left;
        font-size: 17px;
        font-weight: 600;
        color: #1e293b;
        background-color: #ffffff;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #cbd5e1;
        margin-bottom: 10px;
    }
    .dialogue-box {
        direction: ltr;
        text-align: left;
        font-family: monospace;
        font-size: 16px;
        background-color: #eff6ff;
        padding: 15px;
        border-radius: 10px;
        border-left: 4px solid #2563eb;
        white-space: pre-line;
        margin-bottom: 10px;
    }
</style>
""", unsafe_allow_html=True)

# ترويسة المنصة
st.markdown("""
<div class="hero-banner">
    <h1>🇬🇧 منصة الأستاذة / اعتماد السيد أحمد متولي</h1>
    <h3>المنصة المتكاملة للغة الإنجليزية - الصف الأول الإعدادي (المنهج المصري الحديث)</h3>
    <p>مفردات ومترادفات ومضادات • قواعد وتصحيح خطأ • محادثات • مصحح البراجرافات الذكي بالصور</p>
</div>
""", unsafe_allow_html=True)

# أكواد التفعيل الصالحة
VALID_CODES = [str(code).strip().upper() for code in st.secrets.get("VALID_CODES", [])]

if "is_subscribed" not in st.session_state:
    st.session_state.is_subscribed = False

# القائمة الجانبية لتفعيل الحساب وبيانات الدفع
with st.sidebar:
    st.markdown("### 🔐 بوابة تفعيل الطلاب")
    if not st.session_state.is_subscribed:
        st.info("الوحدة الأولى متاحة مجاناً للتجربة. أدخل كود التفعيل لفتح الوحدات الست بالكامل ومصحح البراجرافات.")
        user_code = st.text_input("كود التفعيل:", type="password")
        if st.button("تفعيل الحساب الآن ✅", use_container_width=True):
            if user_code.strip().upper() in VALID_CODES:
                st.session_state.is_subscribed = True
                st.success("تم تفعيل اشتراكك بنجاح!")
                st.rerun()
            else:
                st.error("الكود غير صحيح، يرجى التأكد أو التواصل معنا.")
    else:
        st.success("✅ الحساب مُفعّل (اشتراك دائم)")
        if st.button("تسجيل الخروج", use_container_width=True):
            st.session_state.is_subscribed = False
            st.rerun()

    st.markdown("---")
    st.markdown("""
    <div style="direction: rtl; text-align: right;">
        <h4>💳 بيانات الاشتراك والتواصل:</h4>
        <p>• <b>قيمة الاشتراك:</b> 150 جنيه فقط (مفتوح دائماً)</p>
        <p>• <b>فودافون كاش:</b> 01227125491</p>
        <p>• <b>واتساب لإرسال الإيصال:</b> 01212450623</p>
    </div>
    """, unsafe_allow_html=True)

# التبويبات الرئيسية
tab_units, tab_paragraph = st.tabs([
    "📚 بنك الأسئلة التفاعلي (حسب الوحدات)",
    "✍️ مصحح البراجرافات الذكي (كتابة أو رفع صورة)"
])

# ==========================================
# التبويب الأول: بنك الأسئلة
# ==========================================
with tab_units:
    selected_unit = st.selectbox("اختر الوحدة الدراسية:", list(ALL_UNITS.keys()))
    is_free = "مجاني" in selected_unit

    if not is_free and not st.session_state.is_subscribed:
        st.warning("🔒 هذه الوحدة متاحة للمشتركين فقط.")
        st.markdown("""
        <div class="rtl-box">
            <h4>خطوات تفعيل المنصة بالكامل (70 جنيه فقط):</h4>
            <p>1. حوّل 150 جنيه فودافون كاش على رقم: <b>01227125491</b></p>
            <p>2. أرسل صورة التحويل واسم الطالب على واتساب: <b>01212450623</b> لاستلام كود التفعيل فوراً.</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        unit_data = ALL_UNITS[selected_unit]
        sub_tab1, sub_tab2, sub_tab3, sub_tab4 = st.tabs([
            "🔤 الكلمات والمترادفات والمضادات",
            "⚙️ القواعد (اختيار من متعدد)",
            "✏️ القواعد (تصحيح الخطأ)",
            "💬 المحادثات (Mini-Dialogues)"
        ])

        with sub_tab1:
            st.markdown("#### Choose the correct answer from a, b, c, or d:")
            with st.form(key=f"vocab_form_{selected_unit}"):
                v_answers = {}
                for i, item in enumerate(unit_data["vocab"]):
                    st.markdown(f'<div class="ltr-question">{item["q"]}</div>', unsafe_allow_html=True)
                    v_answers[i] = st.radio("اختر:", item["options"], key=f"v_{selected_unit}_{i}", index=None, label_visibility="collapsed")
                if st.form_submit_button("تصحيح أسئلة الكلمات ✅", use_container_width=True):
                    score = 0
                    for i, item in enumerate(unit_data["vocab"]):
                        if v_answers[i] == item["answer"]:
                            score += 1
                            st.success(f"السؤال {i+1}: إجابة صحيحة ({item['answer']}) 🌟")
                        else:
                            st.error(f"السؤال {i+1}: خطأ ❌ | الصواب: **{item['answer']}**")
                            st.info(f"الشرح: {item['note']}")
                    st.metric("نتيجتك في الكلمات", f"{score} / {len(unit_data['vocab'])}")

        with sub_tab2:
            st.markdown("#### Choose the correct answer from a, b, c, or d:")
            with st.form(key=f"gmcq_form_{selected_unit}"):
                g_answers = {}
                for i, item in enumerate(unit_data["grammar_mcq"]):
                    st.markdown(f'<div class="ltr-question">{item["q"]}</div>', unsafe_allow_html=True)
                    g_answers[i] = st.radio("اختر:", item["options"], key=f"gm_{selected_unit}_{i}", index=None, label_visibility="collapsed")
                if st.form_submit_button("تصحيح أسئلة القواعد ✅", use_container_width=True):
                    score = 0
                    for i, item in enumerate(unit_data["grammar_mcq"]):
                        if g_answers[i] == item["answer"]:
                            score += 1
                            st.success(f"السؤال {i+1}: إجابة صحيحة ({item['answer']}) 🌟")
                        else:
                            st.error(f"السؤال {i+1}: خطأ ❌ | الصواب: **{item['answer']}**")
                            st.info(f"القاعدة: {item['note']}")
                    st.metric("نتيجتك في القواعد", f"{score} / {len(unit_data['grammar_mcq'])}")

        with sub_tab3:
            st.markdown("#### Complete the sentences with the correct form of the word(s) in brackets:")
            with st.form(key=f"gcorr_form_{selected_unit}"):
                c_answers = {}
                for i, item in enumerate(unit_data["grammar_correct"]):
                    st.markdown(f'<div class="ltr-question">{item["q"]}</div>', unsafe_allow_html=True)
                    c_answers[i] = st.text_input("اكتب التصحيح هنا بالإنجليزية:", key=f"gc_{selected_unit}_{i}")
                if st.form_submit_button("تصحيح الإجابات المكتوبة ✅", use_container_width=True):
                    score = 0
                    for i, item in enumerate(unit_data["grammar_correct"]):
                        student_txt = c_answers[i].strip().lower()
                        correct_txt = item["answer"].strip().lower()
                        if student_txt == correct_txt:
                            score += 1
                            st.success(f"السؤال {i+1}: ممتاز! التصحيح ({item['answer']}) صحيح 🌟")
                        else:
                            st.error(f"السؤال {i+1}: إجابتك ({c_answers[i]}) غير دقيقة ❌ | التصحيح الصحيح: **{item['answer']}**")
                            st.info(f"القاعدة: {item['note']}")
                    st.metric("نتيجتك في تصحيح الخطأ", f"{score} / {len(unit_data['grammar_correct'])}")

        with sub_tab4:
            st.markdown("#### Complete the following mini-dialogues:")
            with st.form(key=f"dial_form_{selected_unit}"):
                d_answers = {}
                for i, item in enumerate(unit_data["dialogue"]):
                    st.markdown(f'<div class="dialogue-box">{item["q"]}</div>', unsafe_allow_html=True)
                    d_answers[i] = st.radio("اختر الرد المناسب:", item["options"], key=f"d_{selected_unit}_{i}", index=None, label_visibility="collapsed")
                if st.form_submit_button("تصحيح المحادثات ✅", use_container_width=True):
                    score = 0
                    for i, item in enumerate(unit_data["dialogue"]):
                        if d_answers[i] == item["answer"]:
                            score += 1
                            st.success(f"المحادثة {i+1}: اختيار موفق! 🌟")
                        else:
                            st.error(f"المحادثة {i+1}: اختيار غير مناسب ❌ | الرد الصحيح: **{item['answer']}**")
                            st.info(f"التوضيح: {item['note']}")
                    st.metric("نتيجتك في المحادثات", f"{score} / {len(unit_data['dialogue'])}")
with tab_paragraph:
    st.markdown("""
    <div class="rtl-box">
        <h4>✍️ مصحح البراجرافات الذكي (تحت إشراف أ/ اعتماد متولي)</h4>
        <p>اكتب البراجراف المطلوب منك (حوالي 80 كلمة) أو <b>ارفع صورة واضحة للبراجراف من كراستك</b>، وسيقوم النظام بقراءة خطك وتصحيح الأخطاء الإملائية والنحوية وإعطائك الدرجة النهائية من 6 مع نموذج مثالي!</p>
    </div>
    """, unsafe_allow_html=True)

    if not st.session_state.is_subscribed:
        st.warning("🔒 ميزة تصحيح البراجرافات بالصور متاحة للطلاب المشتركين فقط. أدخل كود التفعيل في القائمة الجانبية.")
    else:
        topic = st.text_input("عنوان البراجراف (Topic):", placeholder="مثال: Life in a digital world / My role model")
        input_method = st.radio("اختر طريقة إدخال البراجراف:", ["📸 رفع صورة البراجراف من الكراسة", "⌨️ كتابة البراجراف نصياً"])

        uploaded_img = None
        typed_text = ""

        if input_method == "📸 رفع صورة البراجراف من الكراسة":
            uploaded_img = st.file_uploader("ارفع صورة واضحة ومضاءة جيداً للبراجراف (JPG / PNG):", type=["jpg", "jpeg", "png"])
            if uploaded_img:
                st.image(uploaded_img, caption="الصورة المرفوعة للتصحيح", width=400)
        else:
            typed_text = st.text_area("اكتب البراجراف هنا باللغة الإنجليزية:", height=200)

        if st.button("🔍 ابدأ التصحيح والتقييم الآن", type="primary", use_container_width=True):
            if "GEMINI_API_KEY" not in st.secrets:
                st.error("⚠️ تنبيه للإدارة: يرجى إضافة مفتاح GEMINI_API_KEY في إعدادات Streamlit Secrets لتفعيل المصحح الذكي.")
            elif not topic:
                st.warning("يرجى كتابة عنوان البراجراف أولاً.")
            elif not uploaded_img and not typed_text.strip():
                st.warning("يرجى رفع صورة البراجراف أو كتابته نصياً أولاً.")
            else:
                with st.spinner("جاري قراءة البراجراف وتصحيحه بدقة..."):
                    try:
                        client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
                        prompt = (
                            "أنت معلم خبير للغة الإنجليزية للمرحلة الإعدادية في مصر (منهج الصف الأول الإعدادي). "
                            f"قام طالب بكتابة براجراف حول موضوع: '{topic}'. "
                            "المطلوب منك: "
                            "1. استخراج النص المكتوب (إذا كان مرفوعاً كصورة). "
                            "2. تقييم البراجراف وإعطاؤه درجة من 6 حسب مواصفات ورقة امتحان أولى إعدادي في مصر (الأفكار، القواعد، التهجئة، علامات الترقيم، وعدد الكلمات). "
                            "3. استخراج الأخطاء النحوية (Grammar) والإملائية (Spelling) في نقاط واضحة مع توضيح التصحيح باللغة العربية المبسطة. "
                            "4. كتابة نسخة مصححة ومحسنة من براجراف الطالب ليتعلم منها."
                        )
                        contents = [prompt]
                        if uploaded_img:
                            img = Image.open(uploaded_img)
                            contents.append(img)
                        else:
                            contents.append(f"نص الطالب:\n{typed_text}")

                        response = client.models.generate_content(
                            model="gemini-2.5-flash",
                            contents=contents
                        )
                        st.markdown("### 📋 تقرير التصحيح والتقييم:")
                        st.markdown(f'<div class="rtl-box">{response.text}</div>', unsafe_allow_html=True)
                    except Exception as e:
                        st.error(f"حدث خطأ أثناء التصحيح: {e}")
