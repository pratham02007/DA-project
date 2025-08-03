import streamlit as st

st.title("📝 Simple Blog Page")

with st.form("blog_form"):
    title = st.text_input("Title of the Blog")
    content = st.text_area("Content of the Blog", height=300)
    submitted = st.form_submit_button("Submit")

if submitted:
    if title and content:
        st.markdown("## ✅ Your Blog Post")
        st.markdown(f"### 📝 {title}")
        st.markdown(content)

        st.markdown("---")
        st.subheader("💬 Comment Section")
        comment = st.text_input("Write a comment...")
        if st.button("Post Comment"):
            if comment:
                st.success(f"Comment Posted: {comment}")
            else:
                st.warning("Please write a comment before posting.")
    else:
        st.warning("Please fill both Title and Content before submitting.")
