import streamlit as st

st.set_page_config(page_title="Tech Helper Bot")

st.title(" Tech Helper Bot")

st.write("Ask technology related questions.")

question = st.text_input("Type your question")

answers = {
    "python": "Python is a popular programming language used in AI, web development and data science.",
    "java": "Java is an object-oriented programming language.",
    "ai": "AI stands for Artificial Intelligence.",
    "machine learning": "Machine Learning enables computers to learn from data.",
    "streamlit": "Streamlit is a framework used to create web applications in Python.",
    "github": "GitHub is a platform used to store and manage code repositories."
}

if st.button("Get Answer"):

    if question:

        found = False

        for keyword, answer in answers.items():

            if keyword in question.lower():

                st.success(answer)

                found = True

                break

        if not found:
            st.warning("Sorry, answer not available.")

    else:
        st.error("Please enter a question.")