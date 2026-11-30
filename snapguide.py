import random
import streamlit as st

Occasions = {
    "Wedding": [
        "Couple portrait: stand close and look at each other, not the camera",
        "Ring close-up: rest the hands together on a flat, clean surface",
        "First dance: shoot: from a little distance and catch them mid-spin",
        "Family group photo: the tallest people stand at the back, the shortest at the front",
        "Flowers and decor details: get close and shoot from a low angle"
    ],
    "Birthday Party": [
        "Cake with candles: turn off the big lights so the flames glow",
        "Blowing out the candles: take the photo just before the breath",
        "Group photo around the cake: everyone leans in toward the middle",
        "Opening gifts: catch the surprised face at the moment of unwrapping",
        "Decorations and balloons: shoot upward to fill the frame with color"
    ],
    "Friends Meetup": [
        "Group selfie: hold the phone slightly above eye level",
        "Candid laughing moment: tell a joke and take the photo while everyone laughs",
        "Food and drinks on the table: shoot from above, with everything in the frame",
        "Walking together: walk side by side and photograph from behind",
        "Funny pose photo: everyone picks a silly pose on the count of three"
    ],
    "Travel": [
        "Famous landmark: stand off to the side instead of dead center",
        "Local food: shoot near a window for natural light",
        "Candid street moment: wait for someone to walk into your frame",
        "Sunset or sunrise: keep the sun at the edge and include a person in silhouette",
        "Selfie with the view: step back so the scenery is clearly visible"
    ],
    "Graduation": [
        "Cap toss: everyone throws on three and you shoot at the top of the throw",
        "Holding the diploma: hold it at chest height with a proud smile",
        "With family: parents stand close on both sides of the graduate",
        "With friends: arms around each other, all in matching gowns",
        "Walking in the gown: walk slowly toward the camera while looking ahead"
    ],
    "Family gathering": [
        "Group photo: arrange everyone in a comfortable and natural pose",
        "Candid moment: capture a spontaneous laugh or conversation",
        "Sharing a meal: photograph the group enjoying food together",
        "Playing games: take pictures of everyone engaged in an activity",
        "Creating memories: focus on the emotional connection between family members"
    ],
    "Portrait": [
        "Headshot: turn the shoulders slightly and keep the chin a little down",
        "Side profile: look at a point far away and keep the neck relaxed",
        "Laughing candid: think of something funny and don't look at the camera",
        "Full body shot: stand with weight on one leg and one hand in a pocket",
        "Close-up of the eyes: face a window and look straight into the lens"
    ],
}


surprise_ideas = [
    "Shoot from a low angle, looking up at the person",
    "Capture a reflection in a window, mirror or puddle",
    "Photograph hands doing something, like holding or pointing",
    "Use a shadow or silhouette against a bright background",
    "Shoot through a frame, like a door, a window or leaves",
    "Get really close and capture one small detail",
    "Take a photo from behind, so the viewer imagines the face",
    "Ask everyone to jump together and shoot mid-air",
    "Find warm light near a window or at sunset",
    "Try a black and white photo to focus on emotion",
]


st.set_page_config(page_title="SnapGuide | Your pocket photographer", page_icon="📸", layout="wide")


st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Fredoka:wght@400;500;600;700&display=swap');
:root { --ink:#3f3556; }
.stApp { background: linear-gradient(145deg,#fffaf0 0%,#fff4f7 48%,#f4fbff 100%); color:var(--ink); font-family:'DM Sans',sans-serif; }
.block-container { max-width: 1120px; padding-top: 2rem; padding-bottom: 3rem; }
h1,h2,h3 { font-family:'Fredoka',sans-serif !important; color:#403356 !important; }
.hero { background:linear-gradient(110deg,#ffe6a8,#ffd3df 54%,#cceaff); border:2px solid white; border-radius:30px; padding:2rem 2.2rem; box-shadow:0 12px 35px rgba(109,86,128,.09); }
.hero h1 { font-size:3.3rem; line-height:1.08; margin:0; }
.hero p { font-size:1.1rem; margin:.8rem 0 0; color:#514466; }
.hero-tag { display:inline-block; background:#ffffffa8; padding:7px 14px; border-radius:30px; font-size:.88rem; margin-bottom:12px; }
.soft-card { background:#fff; border:1px solid #f1e8f4; border-radius:22px; padding:1.1rem 1.25rem; box-shadow:0 8px 24px rgba(100,74,116,.06); margin-bottom:.8rem; }
.tip-card { background:linear-gradient(135deg,#fff8dd,#fff); border:1px solid #ffebad; border-radius:20px; padding:1rem 1.2rem; margin:.65rem 0; color:#554767; }
.surprise { background:linear-gradient(110deg,#d8f5e8,#dff2ff); border:1px solid #c5eadb; border-radius:22px; padding:1.25rem 1.5rem; color:#3c5261; }
div[data-testid="stSelectbox"] > div { background:#fff; border-radius:14px; }
.stButton > button { background:linear-gradient(90deg,#ff9db9,#ffc994); border:0; color:#493b57; border-radius:14px; font-weight:700; padding:.65rem 1rem; }
.stButton > button:hover { border:0; color:#493b57; filter:brightness(1.03); }
div[data-testid="stMetric"] { background:#fff; border-radius:16px; padding:1rem; border:1px solid #f2e9f4; }
footer { visibility:hidden; }
</style>
""", unsafe_allow_html=True)


def get_occasions():
    """Display the numbered occasion menu, preserving the original menu concept."""
    st.markdown("### Pick an occasion and I will show you:")
    # The while loop keeps the original numbered-menu approach.
    number = 1
    occasion_names = []
    while number <= len(Occasions):
        name = list(Occasions.keys())[number - 1]
        occasion_names.append(name)
        st.markdown(f"**{number} — {name}**")
        number = number + 1
    return occasion_names



def pick_occasion(occasion_names):
    """Streamlit version of the original terminal occasion picker."""
    choice = st.selectbox(
        "Please select an occasion by entering the corresponding number:",
        options=list(range(1, len(occasion_names) + 1)),
        format_func=lambda number: f"{number} — {occasion_names[number - 1]}",
        key="occasion_number",
    )
    return occasion_names[choice - 1]



def show_shots(choice):
    """Show the selected occasion's five tips and a random surprise suggestion."""
    st.markdown(f"## Shots & Pose Tips for {choice}")
    for shots in Occasions[choice]:
        st.markdown(f'<div class="tip-card">📷 {shots}</div>', unsafe_allow_html=True)
    surprise = random.choice(surprise_ideas)
    st.markdown(
        f'<div class="surprise"><h3>🎁 Surprise shot idea for you my dear!</h3><p>{surprise}</p></div>',
        unsafe_allow_html=True,
    )


# Welcome text from the user's original program (kept unchanged).
st.markdown("""\n<div class="hero">
  <div class="hero-tag">📸 YOUR LITTLE MOMENT-MAKER</div>
  <h1>Welcome to the SnapGuide!Your pocket photographer.</h1>
  <p>SnapGuide helps you take better photos at any event.</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="soft-card">
Pick an occasion and I will show you:<br>\- 5 shot ideas to capture<br>\- a simple pose tip for each shot<br>\- a surprise idea to try<br><br>
Let's get started!
</div>
""", unsafe_allow_html=True)


# Streamlit reruns the script when a button is clicked; session state makes the
# original repeat-until-exit loop behave across those reruns.
if "snapguide_active" not in st.session_state:
    st.session_state.snapguide_active = True
if "snapguide_show" not in st.session_state:
    st.session_state.snapguide_show = False


if st.session_state.snapguide_active:
    occasion_names = get_occasions()
    choice = pick_occasion(occasion_names)

    if st.button("Show me my shot ideas ✨", use_container_width=True):
        st.session_state.snapguide_show = True

    if st.session_state.snapguide_show:
        show_shots(choice)
        st.markdown("### Would you like to see shots for another occasion?")
        col_yes, col_no = st.columns(2)
        with col_yes:
            if st.button("Yes — let's capture another moment! 💛", use_container_width=True):
                st.session_state.snapguide_show = False
                st.rerun()
        with col_no:
            if st.button("No — I'm done for now 🌷", use_container_width=True):
                st.session_state.snapguide_active = False
                st.session_state.snapguide_show = False
                st.rerun()
else:
    st.markdown("<div class='soft-card' style='text-align:center'><h2>Thank you for using SnapGuide! Happy shooting! 📸</h2></div>", unsafe_allow_html=True)
    if st.button("Start SnapGuide again", use_container_width=True):
        st.session_state.snapguide_active = True
        st.session_state.snapguide_show = False
        st.rerun()

st.markdown("<br><div style='text-align:center;color:#827590;'>Made for the moments you want to keep 💛</div>", unsafe_allow_html=True)
