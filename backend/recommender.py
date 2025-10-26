# recommender.py
import random

def get_outfit_recommendation(query):
    query = query.lower()

    # Simple keyword-based responses (you can later replace with GPT API or ML model)
    if "summer" in query:
        return random.choice([
            "For summer, try a light cotton dress or a sleeveless top with shorts.",
            "A floral summer dress with sandals would look great!",
            "Go for breathable fabrics like linen and pastel shades."
        ])

    elif "winter" in query:
        return random.choice([
            "For winter, a cozy sweater with jeans and boots is perfect!",
            "Try layering with a stylish coat or scarf.",
            "A turtleneck with a wool skirt and boots would be chic."
        ])

    elif "party" in query:
        return random.choice([
            "For a party, go with a sequin dress or a bold jumpsuit!",
            "Try metallic tones or velvet outfits for a night party.",
            "Pair a stylish crop top with a long skirt for a trendy look."
        ])

    elif "casual" in query:
        return random.choice([
            "Casual? How about jeans and a comfy tee?",
            "A simple kurti and leggings or denim shorts would be nice.",
            "Try pairing a plain top with ripped jeans for a relaxed look."
        ])

    elif "formal" in query:
        return random.choice([
            "For formal wear, a blazer over a solid shirt is classic.",
            "Try a pencil skirt and a blouse or a tailored suit.",
            "Neutral colors and clean lines work best for formal events."
        ])

    else:
        return "I'm not sure, but you can try mixing styles! What kind of event or mood are you dressing for?"
