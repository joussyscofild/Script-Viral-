import streamlit as st
from engine import ContentAIEngine

# إعدادات الصفحة
st.set_page_config(page_title="Viral AI Engine", page_icon="🚀", layout="wide")

def main():
    # وضع التنسيقات هنا لضمان عملها بعد تحميل الصفحة
    st.markdown("""
        <style>
        .stTextArea textarea { font-size: 1.1rem !important; }
        .viral-card { 
            background-color: #161b22; 
            padding: 20px; 
            border-radius: 15px; 
            border-left: 5px solid #ff4b4b;
            margin-bottom: 20px;
            color: white;
        }
        </style>
    """, unsafe_allow_index=True)

    st.title("🚀 Content AI Engine PRO MAX")
    st.write("نظام التوليد الفيروسي للمحتوى الصناعي والتجاري")

    user_input = st.text_area("💡 أدخل فكرتك أو المنتج المراد التسويق له:", height=150, placeholder="مثال: عوازل الـ PVC للصناعات الثقيلة...")

    if st.button("🔥 ابدأ السحر - توليد 10 سكربتات"):
        if user_input:
            try:
                engine = ContentAIEngine()
                
                with st.spinner("⏳ جاري التحليل النفسي وتوليد السكربتات..."):
                    result = engine.generate(user_input)
                    
                    st.subheader("📋 المسودة الاحترافية (10 نماذج)")
                    st.markdown(result)
                    
                    st.divider()
                    
                    with st.spinner("🚀 جاري ضخ الفيرالية (Viral Boost)..."):
                        viral_ver = engine.viral_boost(result)
                        st.subheader("🔥 النسخة النهائية القابلة للانتشار")
                        st.markdown(f'<div class="viral-card">{viral_ver}</div>', unsafe_allow_index=True)
                        
                        st.download_button("📥 تحميل المحتوى", viral_ver, file_name="viral_content.md")
            except Exception as e:
                st.error(f"حدث خطأ أثناء الاتصال بـ API: {str(e)}")
        else:
            st.error("الرجاء إدخال نص أولاً!")

if __name__ == "__main__":
    main()
