import streamlit as st

st.set_page_config(page_title="Blackwood Asylum - Horror Game", page_icon="🕯️")

# Dark Horror Theme Styling
st.markdown("""
<style>
.stApp { background-color: #0b0c10; color: #c5c6c7; }
h1, h2, h3 { color: #e63946 !important; font-family: 'Courier New', monospace; }
.stButton>button { background-color: #1f2833; color: #ffffff; border: 1px solid #e63946; width: 100%; border-radius: 5px; }
.stButton>button:hover { background-color: #e63946; color: #000000; }
</style>
""", unsafe_allow_html=True)

# Initialize Game State
if "scene" not in st.session_state:
    st.session_state.scene = "intro"
    st.session_state.sanity = 100
    st.session_state.battery = 100
    st.session_state.inventory = []
    st.session_state.notes_read = 0
    st.session_state.fuse_fixed = False
    st.session_state.safe_opened = False
    st.session_state.log = "Barish ki tez awaz ke darmiyan aapki aankh ek thande farsh par khulti hai..."

def change_scene(new_scene, log_text="", bat_cost=4, san_cost=0, item=None):
    st.session_state.scene = new_scene
    st.session_state.battery = max(0, st.session_state.battery - bat_cost)
    st.session_state.sanity = max(0, st.session_state.sanity - san_cost)
    if item and item not in st.session_state.inventory:
        st.session_state.inventory.append(item)
    if log_text:
        st.session_state.log = log_text

st.title("🕯️ THE BLACKWOOD ASYLUM")
st.caption("Developed by Anabiya Ghouri | Psychological Horror Experience")

# Status Bar (HUD)
c1, c2, c3 = st.columns(3)
c1.metric("🔦 Flashlight", f"{st.session_state.battery}%")
c2.metric("🧠 Sanity", f"{st.session_state.sanity}%")
c3.metric("🎒 Items", len(st.session_state.inventory))

if st.session_state.inventory:
    st.info(f"**Inventory:** {', '.join(st.session_state.inventory)}")

st.markdown("---")

# Game Over Check
if st.session_state.sanity <= 0:
    st.session_state.scene = "bad_end_sanity"
elif st.session_state.battery <= 0 and st.session_state.scene not in ["good_end", "secret_end"]:
    st.session_state.scene = "bad_end_dark"

# ==================== SCENES ====================

if st.session_state.scene == "intro":
    st.subheader("Chapter 1: Barish Aur Band Darwaze")
    st.write("""
    Raat ke 2:15 baj rahe hain. Aap ek investigative journalist hain jo **1998 mein band hone wale Blackwood Mental Asylum** ki haqeeqat janne aaye the. 
    Lekin andar aate hi bhari lohe ka main gate khud-ba-khud lock ho gaya. Aapke paas sirf ek purani torch aur mobile hai jis mein signal nahi hai.
    Samne ek lamba andhera corridor hai jahan se kisi ke chalne ki halki awaz aa rahi hai...
    """)
    if st.button("🔦 Torch jalayein aur Reception Hall ki taraf jayein"):
        change_scene("reception", "Torch ki roshni mein tooti hui kursiyan aur deewar par khoon ke purane dhabbe nazar aate hain.", bat_cost=3)

elif st.session_state.scene == "reception":
    st.subheader("Reception Hall (Ground Floor)")
    st.write(st.session_state.log)
    st.write("""
    Reception desk par ek purani **Visitor Register** khuli pari hai. Dayein taraf **Security Office** ka darwaza hai, bayein taraf **East Wing (Patients Ward)** hai, aur seedhiyan **Basement** ki taraf neeche utarti hain.
    """)
    if st.button("📖 Visitor Register parhein"):
        st.session_state.notes_read += 1
        change_scene("reception", "Register ki aakhri entry: '14 Oct 1998 - Dr. Vance ne sab ko neeche lock kar diya. Code: 1998 yaad rakhna, lekin Ward 4 mein mat jana!'", bat_cost=2, san_cost=5)
    if st.button("🚪 Security Office check karein"):
        change_scene("security", "Security office mein monitors band hain, lekin ek table par kuch chamak raha hai.", bat_cost=4)
    if st.button("🏥 East Wing (Patients Ward) mein jayein"):
        change_scene("east_wing", "Corridor mein kadam rakhte hi darwaza peeche se halka sa hila...", bat_cost=5, san_cost=8)
    if st.button("🪜 Basement ki seedhiyan utrein"):
        change_scene("basement_door", "Basement ke darwaze par ek bhari zanjeer aur padlock laga hai.", bat_cost=4)

elif st.session_state.scene == "security":
    st.subheader("Security Office")
    st.write(st.session_state.log)
    st.write("Deewar par ek **Fuse Box** hai jis ki taarein kati hui hain, aur ek steel ki almari (Locker) hai.")
    if "Extra Battery" not in st.session_state.inventory:
        if st.button("🔋 Drawer khol kar Extra Battery uthayein"):
            st.session_state.battery = min(100, st.session_state.battery + 45)
            change_scene("security", "Aapko ek working battery mil gayi! Flashlight charge ho gayi.", bat_cost=0, item="Extra Battery")
    if "Rusty Key" not in st.session_state.inventory:
        if st.button("🗝️ Key-board se 'Rusty Key' uthayein"):
            change_scene("security", "Aapne deewar par latki hui zang-alood chabi (Rusty Key) utha li.", bat_cost=2, item="Rusty Key")
    if st.button("🔍 Security Monitor ke peeche dekhein"):
        change_scene("security", "Monitor ke peeche kisi ne kharocha hai: 'WO AWAZ SUNTA HAI... AGAR CHALNE KI AWAZ AAYE TO CHUP JANA.'", bat_cost=3, san_cost=10)
    if st.button("⬅️ Wapas Reception Hall jayein"):
        change_scene("reception", "Aap ehtiyat se wapas Reception Hall aa gaye.", bat_cost=3)

elif st.session_state.scene == "east_wing":
    st.subheader("Chapter 2: East Wing - Khamosh Wards")
    st.write(st.session_state.log)
    st.write("""
    Yeh lamba corridor wheelchairs aur toote hue stretchers se bhara hai. Achanak corridor ke aakhri sire par kisi ke ghaseet kar chalne ki awaz aati hai!
    Aapke paas **Ward 1 (Doctor's Cabin)** aur **Ward 4 (Isolation Room)** hain.
    """)
    if st.button("🙈 Foran Ward 1 ke bed ke neeche chup jayein!"):
        change_scene("ward1", "Aap saans rok kar bed ke neeche chup gaye. Ek lamba saya bahar se guzar gaya... aap bach gaye!", bat_cost=3, san_cost=5)
    if st.button("🏃 Ward 4 ki taraf bhagein"):
        change_scene("ward4", "Aap bhag kar Ward 4 mein ghuse! Aapke dil ki dhadkan tez hai.", bat_cost=6, san_cost=20)
    if st.button("⬅️ Wapas Reception Hall bhagein"):
        change_scene("reception", "Aap tezi se wapas Reception Hall ki taraf bhage!", bat_cost=5, san_cost=10)

elif st.session_state.scene == "ward1":
    st.subheader("Ward 1: Dr. Vance Ka Cabin")
    st.write(st.session_state.log)
    st.write("Table par ek **Audio Recorder** aur ek **Locked Safe** para hai.")
    if st.button("🎙️ Audio Recorder chalayein"):
        change_scene("ward1", "Tape awaz: 'Experiment fail ho gaya hai. Main gate ki Master Key main ne Basement ke generator room mein chupa di hai. Safe ka code meri beti ki paidaish ka saal hai: 1984.'", bat_cost=3, san_cost=8)
    if not st.session_state.safe_opened:
        code = st.text_input("🔒 Safe ka 4-digit code darj karein:", max_chars=4)
        if st.button("🔓 Safe kholein"):
            if code == "1984":
                st.session_state.safe_opened = True
                change_scene("ward1", "Click! Safe khul gaya. Andar se ek 'Fuse' aur 'Secret File' mili!", bat_cost=2, item="Main Fuse")
            else:
                change_scene("ward1", "Ghalat code! Safe se tez alarm ki awaz aayi—kuch corridor mein aapki taraf aa raha hai!", bat_cost=4, san_cost=15)
    else:
        st.success("Safe khula hua hai.")
    if st.button("🚪 Corridor mein wapas niklein"):
        change_scene("east_wing", "Aap darwaza thora sa khol kar bahar dekhte hain—rasta saaf hai.", bat_cost=3)

elif st.session_state.scene == "ward4":
    st.subheader("Ward 4: Isolation Room")
    st.write(st.session_state.log)
    st.write("Kamre ki deewaron par hazaron baar ek hi jumla likha hai: **'DON'T LOOK AT THE MIRROR'**.")
    if st.button("🪞 Toote hue sheeshe (Mirror) mein dekhein"):
        change_scene("ward4", "Sheeshe mein aapke peeche ek khooni chehra khara muskurata nazar aaya! Aapki cheekh nikal gayi!", bat_cost=5, san_cost=35)
    if "Basement Key" not in st.session_state.inventory:
        if st.button("🛏️ Purane gadday (Mattress) ke neeche check karein"):
            change_scene("ward4", "Mattress ke neeche se ek bhari lohe ki 'Basement Key' mili!", bat_cost=4, san_cost=5, item="Basement Key")
    if st.button("⬅️ Wapas East Wing niklein"):
        change_scene("east_wing", "Aap jaldi se Ward 4 se bahar nikal aaye.", bat_cost=3)

elif st.session_state.scene == "basement_door":
    st.subheader("Chapter 3: Basement Ka Darwaza")
    st.write(st.session_state.log)
    if "Basement Key" in st.session_state.inventory:
        if st.button("🔑 'Basement Key' se tala kholein aur neeche jayein"):
            change_scene("basement", "Zang-alood tala khul gaya. Thandi aur badboodar hawa neeche se aa rahi hai...", bat_cost=5, san_cost=10)
    else:
        st.warning("Is darwaze ko kholne ke liye aapko 'Basement Key' chahiye (East Wing mein talash karein).")
    if st.button("⬅️ Wapas Reception Hall jayein"):
        change_scene("reception", "Aap seedhiyan charh kar wapas upar aa gaye.", bat_cost=3)

elif st.session_state.scene == "basement":
    st.subheader("Basement: Generator & Morgue")
    st.write(st.session_state.log)
    st.write("Basement mein ghup andhera hai. Aapke samne **Generator Room** hai aur baghal mein **Old Morgue**.")
    if "Main Fuse" in st.session_state.inventory and not st.session_state.fuse_fixed:
        if st.button("⚡ Generator mein 'Main Fuse' lagayein"):
            st.session_state.fuse_fixed = True
            change_scene("basement", "Generator garaj kar chal para! Asylum ki purani lights jhilmilane lagin aur Master Key ka box khul gaya!", bat_cost=2, item="Master Gate Key")
    elif not st.session_state.fuse_fixed:
        st.warning("Generator band hai. Isay chalane ke liye 'Main Fuse' chahiye (Dr. Vance ke safe mein check karein).")
    
    if st.button("🧊 Old Morgue check karein"):
        change_scene("basement", "Morgue ka ek drawer khud-ba-khud khula aur andar se ek thanda haath aapke kandhe ko chhoo gaya!", bat_cost=5, san_cost=25)

