# import streamlit as st
# from src.generator import generate_questions
# from src.inference import FillMaskModel

# st.title("Fill in the Blank Demo")

# difficulty = st.selectbox("Select difficulty:", ["easy", "medium", "hard"])
# n = st.slider("Number of questions", 1, 10, 5)

# if st.button("Start Quiz"):
#     qs = generate_questions(difficulty, n)
#     solver = FillMaskModel()

#     score = 0
#     answered = 0

#     for q in qs:
#         question_text = q["question"].strip()
#         correct_ans = q["answer"].strip() if q["answer"] else "(no answer provided)"

#         # Ensure ___ exists
#         if "___" not in question_text:
#             words = question_text.split()
#             if len(words) > 2:
#                 words[1] = "___"   # mask 2nd word as fallback
#                 question_text = " ".join(words)

#         # Replace ___ with [MASK] for BERT
#         masked_q = question_text.replace("___", "[MASK]")

#         try:
#             preds = solver.predict(masked_q)
#             top_pred = preds[0]["token_str"]

#             st.write(f"**Q:** {question_text}")
#             st.write(f"✅ Correct: {correct_ans} | 🤖 Model: {top_pred}")

#             if top_pred.lower() == correct_ans.lower():
#                 score += 1
#             answered += 1
#         except Exception as e:
#             st.error(f"Error solving: {question_text} | {e}")

#     if answered > 0:
#         st.subheader(f"Final Score: {score}/{answered} ({(score/answered)*100:.2f}%)")
#     else:
#         st.subheader("No valid questions could be processed.")




# src/ui.py (only the quiz block changes a bit)
import streamlit as st
from src.generator import generate_questions
from src.inference import FillMaskModel

st.title("Fill in the Blank Demo")

difficulty = st.selectbox("Select difficulty:", ["easy", "medium", "hard"])
n = st.slider("Number of questions", 1, 10, 5)

if st.button("Start Quiz"):
    solver = FillMaskModel()  # moved before generation
    qs = generate_questions(difficulty, n, solver=solver)  # pass solver in

    score = 0
    answered = 0

    for q in qs:
        question_text = q["question"].strip()
        correct_ans = q["answer"].strip()

        # Should already contain ___ thanks to generator, but keep this safe-guard:
        if "___" not in question_text:
            words = question_text.split()
            if len(words) > 2:
                words[1] = "___"
                question_text = " ".join(words)

        masked_q = question_text.replace("___", "[MASK]")

        try:
            preds = solver.predict(masked_q)
            top_pred = preds[0]["token_str"]

            st.write(f"**Q:** {question_text}")
            st.write(f"✅ Correct: {correct_ans} | 🤖 Model: {top_pred}")

            if top_pred.lower() == correct_ans.lower():
                score += 1
            answered += 1
        except Exception as e:
            st.error(f"Error solving: {question_text} | {e}")

    if answered > 0:
        st.subheader(f"Final Score: {score}/{answered} ({(score/answered)*100:.2f}%)")
    else:
        st.subheader("No valid questions could be processed.")

