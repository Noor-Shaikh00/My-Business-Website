import streamlit as st

st.set_page_config(page_title="My Business Website", layout="wide")

# ---------------------
# CSS Styling
# ---------------------
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #ffffff, #f9faff, #eef7ff);
    color: #333;
    font-family: 'Segoe UI', sans-serif;
}

/* Rainbow animated headings */
.rainbow-title {
    font-size: 48px;
    font-weight: 700;
    background: linear-gradient(90deg, #ff6b6b, #feca57, #48dbfb, #1dd1a1, #a29bfe);
    background-size: 400% 400%;
    -webkit-background-clip: text;
    color: transparent;
    animation: rainbowSlide 5s linear infinite;
    text-align: center;
    margin-bottom: 20px;
}

/* Rainbow animation keyframes */
@keyframes rainbowSlide {
    0% {background-position: 0%;}
    50% {background-position: 100%;}
    100% {background-position: 0%;}
}

/* Section cards */
.card {
    padding: 20px;
    border-radius: 15px;
    background: #ffffffaa;
    border: 2px solid #d0e2ff;
    transition: transform 0.3s, box-shadow 0.3s;
    margin-bottom: 20px;
}

.card:hover {
    transform: translateY(-10px);
    box-shadow: 0px 10px 20px rgba(0,0,0,0.1);
}

/* Buttons */
.btn {
    background: linear-gradient(90deg, #ff6b6b, #feca57, #48dbfb, #1dd1a1);
    background-size: 300% 300%;
    animation: rainbowSlide 4s linear infinite;
    padding: 15px 35px;
    font-size: 20px;
    font-weight: bold;
    border: none;
    border-radius: 12px;
    color: white;
    cursor: pointer;
    text-align: center;
    display: inline-block;
    margin-top: 10px;
    text-decoration: none;
}

.btn:hover {
    transform: scale(1.05);
}

/* Footer */
.footer {
    margin-top: 50px;
    font-size: 22px;
    font-weight: 600;
    text-align: center;
    background: linear-gradient(90deg, #ff6b6b, #feca57, #48dbfb, #1dd1a1);
    background-size: 400% 400%;
    -webkit-background-clip: text;
    color: transparent;
    animation: rainbowSlide 5s linear infinite;
    padding-bottom: 20px;
}

/* Paragraph text for About */
.about-text {
    font-size: 18px;
    text-align: center;
    color: #555;
    max-width: 900px;
    margin: 0 auto 30px auto;
}
</style>
""", unsafe_allow_html=True)

# ---------------------
# HOME Section
# ---------------------
st.markdown("<h1 class='rainbow-title'>Welcome to My Business</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;font-size:20px;'>Professional services with modern design. Let’s grow together!</p>", unsafe_allow_html=True)
st.markdown("---")

# ---------------------
# ABOUT Section
# ---------------------
st.markdown("<h2 class='rainbow-title'>About Us</h2>", unsafe_allow_html=True)
st.markdown("<p class='about-text'>We are a dedicated team providing high-quality services to help your business grow. With expertise in web development, mobile apps, and digital marketing, we aim to deliver modern and creative solutions for every client.</p>", unsafe_allow_html=True)
st.markdown("---")

# ---------------------
# SERVICES Section
# ---------------------
st.markdown("<h2 class='rainbow-title'>Our Services</h2>", unsafe_allow_html=True)

cols = st.columns(3)

services = [
    {"title": "Web Development", "desc": "Modern websites with responsive design and SEO friendly."},
    {"title": "Mobile Apps", "desc": "Beautiful mobile apps for Android and iOS with smooth UI."},
    {"title": "Digital Marketing", "desc": "Grow your business online with targeted strategies."}
]

for col, service in zip(cols, services):
    col.markdown(f"<div class='card'><h3>{service['title']}</h3><p>{service['desc']}</p></div>", unsafe_allow_html=True)

st.markdown("---")

# ---------------------
# PRICING Section
# ---------------------
st.markdown("<h2 class='rainbow-title'>Pricing Plans</h2>", unsafe_allow_html=True)

pricing_cols = st.columns(3)

plans = [
    {"name": "Basic", "price": "$49/month", "features": ["1 Website", "Basic Support", "SEO Optimization"]},
    {"name": "Standard", "price": "$99/month", "features": ["5 Websites", "Priority Support", "SEO & Analytics"]},
    {"name": "Premium", "price": "$199/month", "features": ["Unlimited Websites", "24/7 Support", "Advanced Analytics"]}
]

for col, plan in zip(pricing_cols, plans):
    feature_list = "".join([f"<li>{f}</li>" for f in plan['features']])
    col.markdown(f"<div class='card'><h3>{plan['name']}</h3><h4>{plan['price']}</h4><ul>{feature_list}</ul></div>", unsafe_allow_html=True)

st.markdown("---")

# ---------------------
# CONTACT Section
# ---------------------
st.markdown("<h2 class='rainbow-title'>Contact Us</h2>", unsafe_allow_html=True)

with st.form(key='contact_form'):
    name = st.text_input("Name")
    email = st.text_input("Email")
    message = st.text_area("Message")
    submit = st.form_submit_button("Send Message")
    if submit:
        st.success("Thank you! Your message has been sent.")

# WhatsApp Button
whatsapp_link = "https://wa.me/923132272190"
st.markdown(f"<a href='{whatsapp_link}' target='_blank' class='btn'>Chat on WhatsApp</a>", unsafe_allow_html=True)

# ---------------------
# Footer
# ---------------------
st.markdown("<div class='footer'>Developed by Noor Shaikh</div>", unsafe_allow_html=True)
