
import streamlit as st

st.set_page_config(
    page_title="Disha | Find Your Direction",
    page_icon="🧭",
    layout="centered"
)

# -------------------------
# PAGE DESIGN
# -------------------------

st.markdown("""
<style>
.stApp {
    background:
        linear-gradient(
            rgba(4, 10, 22, 0.48),
            rgba(4, 10, 22, 0.68)
        ),
        url("https://www.sofia.edu/wp-content/uploads/2021/10/15.jpg");

    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    background-attachment: fixed;
}
}

.block-container {
    max-width: 680px;
    padding: 2rem 1.5rem 3rem 1.5rem;
}

header, footer {
    visibility: hidden;
}

.brand {
    font-size: 35px;
    font-weight: 750;
    color: white;
    letter-spacing: 1px;
}

.brand span {
    color: #70B5FF;
}

.tagline {
    font-size: 20px;
    color: #AABBD0;
    letter-spacing: 2px;
    margin-top: 5px;
}

.eyebrow {
    color: #80B9FF;
    font-size: 12px;
    font-weight: 650;
    letter-spacing: 2px;
    margin-top: 30px;
}

.headline {
    font-size: clamp(16px, 7vw, 54px);
    line-height: 1.12;
    font-weight: 750;
    color: #FFFFFF;
    letter-spacing: -1.5px;
    margin-top: 15px;
}

.subheadline {
    color: #C6D9EF;
    font-size: 13px;
    font-weight: 500;
    margin-top: 14px;
}

.description {
    color: #B4C2D5;
    font-size: 15px;
    line-height: 1.85;
    margin-top: 17px;
    margin-bottom: 25px;
}

.hero-image {
    width: 100%;
    height: 270px;
    object-fit: cover;
    object-position: center;
    border-radius: 18px;
    margin-top: 25px;
}

.note {
    color: #AABBD0;
    text-align: center;
    font-size: 12px;
    margin-top: 17px;
}

.stButton button {
    background: #2868DF;
    color: white;
    border: none;
    border-radius: 12px;
    height: 55px;
    font-size: 16px;
    font-weight: 650;
    width: 100%;
}

.stButton button:hover {
    background: #4485F5;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# -------------------------
# BRAND
# -------------------------

st.markdown("""
<div class="brand">◈ Disha<span>.</span></div>
<div class="tagline">A LITTLE GUIDANCE, A LOT OF POSSIBILITIES.</div>
""", unsafe_allow_html=True)


# -------------------------
# HERO IMAGE
# -------------------------




# -------------------------
# HOMEPAGE TEXT
# -------------------------

st.markdown("""
<div class="eyebrow">YOUR JOURNEY STARTS HERE</div>

<div class="headline">
It's okay not to have it all figured out.
</div>

<div class="subheadline">
Let's figure it out together.
</div>

<div class="description">
There are more possibilities than you think.
Explore careers, understand your options and
hear from people who've been where you are.
</div>
""", unsafe_allow_html=True)


# -------------------------
# START BUTTON
# -------------------------

if "started" not in st.session_state:
    st.session_state.started = False

if not st.session_state.started:

    if st.button("Let's get started  →"):
        st.session_state.started = True
        st.rerun()

    st.markdown("""
    <div class="note">
    No pressure. No perfect answers. Just possibilities.
    </div>
    """, unsafe_allow_html=True)

else:

    st.markdown("---")

    st.subheader("First, let's get to know you.")

    name = st.text_input("What should we call you?")

    stage = st.selectbox(
        "Where are you in your academic journey?",
        ["Class 10", "Class 11", "Class 12",
         "Undergraduate", "Graduate"]
    )

    if st.button("Continue"):
        if name:
            st.success(
                f"Welcome, {name}. Let's explore your possibilities."
            )
        else:
            st.warning("Please enter your name.")
