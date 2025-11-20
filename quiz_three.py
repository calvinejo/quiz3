import streamlit as st

# Configuration de la page
st.set_page_config(page_title="QCM Remplacement des Sucker Rods", page_icon="✅")

# --- CONSTANTES ET DONNÉES ---
PASS_MARK = 70
QUESTIONS = [
    (
        "Quel est l’objectif principal de cette consigne ?",
        {
            "A": "Réduire le temps de fishing",
            "B": "Optimiser l’utilisation des sucker rods",
            "C": "Augmenter la vitesse de pompage",
            "D": "Réduire la longueur de la string",
        },
        "B",
        "La consigne vise avant tout à optimiser l’utilisation et la durée de vie des sucker rods."
    ),
    (
        "En cas de casse sur le corps d’une sucker rod « N », quels éléments doivent être remplacés ?",
        {
            "A": "Seulement la sucker rod « N »",
            "B": "Les sucker rods « N-1 », « N », « N+1 » et les centralizers « N » et « N+1 »",
            "C": "Toute la string",
            "D": "Les deux sucker rods les plus proches",
        },
        "B",
        "On remplace les rods N-1, N, N+1 ainsi que les centralizers N et N+1."
    ),
    (
        "En cas de casse au niveau d’un centralizer « N », que faut-il remplacer ?",
        {
            "A": "Le centralizer uniquement",
            "B": "La sucker rod « N » uniquement",
            "C": "Les sucker rods « N-1 » et « N »",
            "D": "Toute la section concernée",
        },
        "C",
        "Une casse au niveau d’un centralizer impose le remplacement des sucker rods N-1 et N."
    ),
    (
        "Quand faut-il remplacer toute la string de sucker rods ?",
        {
            "A": "Après 5 runs",
            "B": "Après 8 runs ou si 75 % des connexions présentent des signes de fatigue avancée",
            "C": "Après chaque fishing",
            "D": "Après 10 runs",
        },
        "B",
        "Toute la string est remplacée après 8 runs ou si 75 % des connexions montrent une fatigue avancée."
    ),
    (
        "Quels signes indiquent une fatigue avancée des connexions ?",
        {
            "A": "Filetage propre",
            "B": "Boursoufflures, filetages endommagés, casses multiples",
            "C": "Couleur sombre",
            "D": "Présence de graisse",
        },
        "B",
        "Boursoufflures, filetages abîmés et casses multiples sont des signes de fatigue avancée."
    ),
    (
        "Quand faut-il remplacer une polished rod ?",
        {
            "A": "Si elle est trop longue",
            "B": "En cas de flexion excessive, filetage inférieur endommagé ou surface trop rugueuse",
            "C": "Si elle est trop lisse",
            "D": "Après chaque run",
        },
        "B",
        "Une polished rod doit être changée si elle est tordue, si le filetage inférieur est endommagé ou si la surface est trop rugueuse."
    ),
    (
        "Quel écartement maximum est toléré entre les deux parties d’un shear coupling ?",
        {
            "A": "1 mm",
            "B": "2 mm",
            "C": "3 mm",
            "D": "5 mm",
        },
        "B",
        "L’écartement maximal toléré entre les deux parties d’un shear coupling est de 2 mm."
    ),
    (
        "Que faut-il vérifier sur un polished rod coupling avant de le réutiliser ?",
        {
            "A": "Sa couleur",
            "B": "L’état des filetages",
            "C": "Sa longueur",
            "D": "Sa rugosité",
        },
        "B",
        "Avant réutilisation, on vérifie en priorité l’état des filetages du polished rod coupling."
    ),
    (
        "Les runs de fishing sont-ils comptabilisés dans le nombre de runs pour le remplacement de la string ?",
        {
            "A": "Oui",
            "B": "Non",
            "C": "Seulement si le fishing est complet",
            "D": "Seulement si le rotor est utilisé",
        },
        "B",
        "Les runs de fishing ne sont pas comptabilisés dans le nombre de runs de la string."
    ),
    (
        "Quel élément doit figurer dans le reporting après remplacement ?",
        {
            "A": "Profondeur et type de casse",
            "B": "Nom du superviseur",
            "C": "Température du puits",
            "D": "Pression de surface",
        },
        "A",
        "Le reporting doit mentionner la profondeur et le type de casse pour le suivi et l’analyse."
    ),
]

# --- GESTION DE L'ÉTAT (Session State) ---
if 'current_question' not in st.session_state:
    st.session_state.current_question = 0
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'user_answers' not in st.session_state:
    st.session_state.user_answers = []
if 'quiz_finished' not in st.session_state:
    st.session_state.quiz_finished = False

# --- FONCTIONS ---
def submit_answer(user_choice, correct_response):
    is_correct = (user_choice == correct_response)
    if is_correct:
        st.session_state.score += 1

    st.session_state.user_answers.append(
        {
            "q_index": st.session_state.current_question,
            "user": user_choice,
            "correct": correct_response,
            "is_correct": is_correct,
        }
    )

    if st.session_state.current_question < len(QUESTIONS) - 1:
        st.session_state.current_question += 1
    else:
        st.session_state.quiz_finished = True


def restart_quiz():
    st.session_state.current_question = 0
    st.session_state.score = 0
    st.session_state.user_answers = []
    st.session_state.quiz_finished = False

# --- INTERFACE UTILISATEUR ---
st.title("QCM – Consigne de remplacement des Sucker Rods")

if not st.session_state.quiz_finished:
    q_idx = st.session_state.current_question
    question_text, options, correct_resp, explanation = QUESTIONS[q_idx]

    st.progress(q_idx / len(QUESTIONS))
    st.subheader(f"Question {q_idx + 1}/{len(QUESTIONS)}")
    st.write(f"**{question_text}**")

    choice_label = st.radio(
        "Choisissez une réponse :",
        list(options.keys()),
        format_func=lambda x: f"{x}) {options[x]}",
        key=f"radio_{q_idx}",
    )

    if st.button("Valider", type="primary"):
        submit_answer(choice_label, correct_resp)
        st.rerun()

else:
    st.balloons()
    total = len(QUESTIONS)
    score_pct = round(st.session_state.score * 100.0 / total, 2)

    st.write("---")
    st.header(f"Résultat : {st.session_state.score}/{total} ({score_pct}%)")

    if score_pct >= PASS_MARK:
        st.success("🎉 Félicitations : Test réussi !")
    else:
        st.error("⚠️ Échec : Vous n'avez pas atteint le seuil requis.")

    with st.expander("Voir le détail des corrections"):
        for i, ans in enumerate(st.session_state.user_answers):
            q_data = QUESTIONS[i]
            status = "✅" if ans["is_correct"] else "❌"
            st.markdown(f"**Q{i+1} {status}** : {q_data[0]}")
            st.markdown(f"Votre réponse : {ans['user']}")
            st.markdown(f"Bonne réponse : **{ans['correct']}**")
            st.info(f"Note : {q_data[3]}")
            st.markdown("---")

    st.button("Recommencer le QCM", on_click=restart_quiz)
