# filename: app.py
import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import io

# ---------------- Configuration ----------------

base_img_path = "./templates/revo-template.png"
font_bold = "./fonts/Montserrat_Bold.ttf"

draw_config = {
    "name": {"coords": (1540, 289), "font_sizes": 114, "color": (0, 0, 0)},
    "role": {"coords": (1532, 420), "font_sizes": 64, "color": (128, 128, 128)},
    "website": {"coords": (1532, 540), "font_sizes": 66, "color": (0, 214, 255)},
    "phone": {"coords": (1010, 540), "font_sizes": 66, "color": (0, 0, 0)},
}

SPACING = 40  # spacing between elements in same line 

# ---------------- Streamlit GUI ----------------

st.title("Signature Generator")

name = st.text_input("Name")
role = st.text_input("Role")
phone = st.text_input("Phone")
website = st.text_input("Domain")

if st.button("Generate Signature"):

    # Check required fields
    if not all([name.strip(), role.strip(), phone.strip(), website.strip()]):
        st.error("⚠️ All fields are required!")
    else:
        # Create image
        img = Image.open(base_img_path).convert("RGB")
        draw = ImageDraw.Draw(img)

        # ----- Website (right-aligned) -----
        website_font = ImageFont.truetype(font_bold, draw_config["website"]["font_sizes"])
        website_text = website
        website_coords = draw_config["website"]["coords"]
        draw.text(website_coords, website_text, font=website_font,
                  fill=draw_config["website"]["color"], anchor="ra")

        # Measure website width
        bbox = draw.textbbox((0,0), website_text, font=website_font)
        website_width = bbox[2] - bbox[0]

        # ----- Phone (dynamic position) -----
        phone_font = ImageFont.truetype(font_bold, draw_config["phone"]["font_sizes"])
        phone_text = phone
        phone_y = draw_config["phone"]["coords"][1]
        phone_x = website_coords[0] - website_width - SPACING
        draw.text((phone_x, phone_y), phone_text, font=phone_font,
                  fill=draw_config["phone"]["color"], anchor="ra")

        # ----- Name and Role -----
        for item in ["name", "role"]:
            item_font = ImageFont.truetype(font_bold, draw_config[item]["font_sizes"])
            item_text = name if item=="name" else role
            draw.text(draw_config[item]["coords"], item_text, font=item_font,
                      fill=draw_config[item]["color"], anchor="ra")

        # ----- Preview in Streamlit -----
        st.image(img)

        # ----- Download button -----
        buf = io.BytesIO()
        img.save(buf, format="PNG")
        buf.seek(0)
        st.download_button(
            label="⬇️ Download Signature",
            data=buf,
            file_name=f"{name.replace(' ', '_')}.png",
            mime="image/png"
        )
