import json
import os
from anthropic import Anthropic

# SET API KEY
# Make sure to set ANTHROPIC_API_KEY environment variable
client = Anthropic("enter your API key here")


#the siwamed chemist data 

chemist_data = {
    "painkillers": {
        "panadol advanced(20 tablets)": 240,
        "panadol advanced(per pair)":20,
        "panadol extra(20 tablets)": 240,
        "panadol extra(per pair)": 20,
        "paracetamol(20 tablets)":200,
        "paracetamol(per pair)": 10,
        "ibrufoen(20 tablets)": 150,
        "ibrufoen(per pair)": 5,
        "siclofen(10 tablets)": 150,
        "siclofen(per pair)": 20,
        "diclofenac 50mg(10 tablets)": 150,
        "diclofenac 50mg(per pair)":5,
        "diclofenac 75mg injection(per ampoule)": 250,
        "zulu MR(20 tablets)": 1000,
        "zulu MR(per pair)": 50,
        "strepsils lozenges(24 tablets)": 500,
        "strepsils lozenges(per pair)": 40,
        "kaluma lozenges(whole pack)": 700,
        "kaluma lozenges(per pair)": 20,
    },
    
    "supplements": {
        "vitamin C(100 tablets)": 800,
        "vitamin C(per pair)": 5,
        "vitamin c effervecent(20 tablets)": 1200,
        "vitamin c effervecent(per pair)": 50,
        "multivitamins(30 tablets)": 1500,
        "multivitamins(per pair)": 50,
        "multivitamins(60 tablets)": 2500,
        "multivitamins(per pair)": 50,
        "pregnacare(whole pack)": 1500,
        "seven seas cod liver oil(30 tablets)": 1000,
        "seven seas cod liver oil(per bottle)": 600,
        "omega 3(30 tablets)": 2000,
    },

    "sex related products": {
        "trust condoms classic": 50,
        "trust studded condoms": 100,
        "trust studded condoms": 100,
        "kiss condoms": 50,
        "kiss studded condoms":100,
        "kiss chocolate condoms": 100,
        "kiss strawberry condoms": 100,
        "durex classic condoms":600,
        "durex featherlite condoms": 800,
        "durex extra safe condoms": 1000,
        "kly lubricant": 100,
        "tantra titan gel gold": 1900,
        "tantra titan gel silver": 1500,
    },
    "first aid": {
        "bandages 50mm": 50,
        "bandages 100mm": 100,
        "bandages 150mm": 150,
        "zinc oxide cream 30g": 170,
        "zinc oxide cream 50g": 250,
        "betadine solution 100ml": 200,
        "surgical spirit 100ml": 200,
        "surgical spirit 500ml": 500,
        "surgical spirit 1L": 1000,
       "deep heat cream 30g": 250,
       "deep freeze cream 30g": 350,
       "deep heat spray 100ml": 1200,
       "deep freeze spray 100ml": 1500,
       "hydrogen peroxide 100ml": 200,
       "hydrogen peroxide 500ml": 500,
    },
    "bacterial infections": {
        "amoxicillin 500mg(10 tablets)": 200,
        "amoxicillin syrup 100ml": 250,
        "amoxicillin injection(per ampoule)": 800,
        "secnidazole 500mg(10 tablets)": 150,
        "secnidazole syrup 100ml": 200,
        "spamclox 500mg(10 tablets)": 250,
    },
    "SERVICES": {
        "blood pressure check": 200,
        "blood sugar check": 200,
        "cholesterol check": 300,
        "HIV test": 500,
        "malaria test": 300,
        "pregnancy test": 200,
    },   
}
symptom_data = {
    "headache": "You may be experiencing a headache. Consider taking a painkiller like Panadol or Ibuprofen. Make sure to stay hydrated and rest.",
    "fever": "You may have a fever. It's important to monitor your temperature and stay hydrated. You can take paracetamol to help reduce the fever.",
    "cough": "A cough can be caused by various factors. Consider using cough syrup or lozenges. If the cough persists, consult a healthcare professional.",
    "stomach ache": "Stomach aches can be caused by indigestion or other issues. You may try antacids or consult a doctor if the pain is severe.",
    "allergy": "If you are experiencing allergy symptoms, consider taking antihistamines and avoiding allergens. Consult a doctor if symptoms persist.",
    "cold": "For cold symptoms, rest and stay hydrated. Over-the-counter cold medications may help alleviate symptoms.",
    "flu": "Flu symptoms can include fever, body aches, and fatigue. Rest, hydration, and over-the-counter medications can help manage symptoms.",
    "back pain": "Back pain can be alleviated with rest, gentle stretching, and over-the-counter pain relievers. Consult a doctor if the pain is severe or persistent.",
    "skin rash": "Skin rashes can be caused by allergies or infections. Consider using topical creams and consult a dermatologist if the rash persists.",
    "sore throat": "A sore throat can be relieved with warm fluids, throat lozenges, and over-the-counter pain relievers. If it persists, see a doctor."
}
# function to greet the user

def greet_user(name):
    greeting = f"Hello, {name}! Welcome to SiwaMed Chemist. How can I assist you today?"
    instructions = "Type 'menu' to see all products and their prices, or type 'exit' to leave the chat."
    return greeting + " " + instructions

#function to calculate the total cost of selected products in the chemist_data dictionary
def calculate_total(user_input):
    text=user_input.lower()
    total=0
    matched_products=[]
    for category,products in chemist_data.items():
        for product, price in products.items():
            if product in text:
                total+=price
                matched_products.append(product)
    return total, matched_products

# AI response function
def generate_response(user_input):
    total, products = calculate_total(user_input)
    prompt = f"""
    ROLE: 
    You are a helpful assistant for SiwaMed Chemist.
    you are also a proffessional assistant of Ruth kamau and help her customers with their queries about the products and services offered by SiwaMed Chemist.
    TASK:
    you will answer customer questions about services offered by siwaMed chemist and their prices.
    you will also answer questions regarding symptoms and suggest products that can help with the symptoms.
    CONTEXT:
    Here is the price list:
    {json.dumps(chemist_data, indent=2)}
    Here are the symptom suggestions:
    {json.dumps(symptom_data, indent=2)}
    RULES:
    - Be short and clear
    -be friendly polite proffessional and helpful 
    -you can also speak in kiswahili if the user prefers that 
    -you can suggest other products that can alternatively help with the symptoms or condition the user is experiencing
    - If products are mentioned, confirm and show total
    - If symptoms are mentioned, suggest products that can help with the symptoms and their prices
    - If the user asks for the menu, show the full price list
    -never give medical advice, always suggest the user to consult a healthcare professional for any medical concerns
    -never give suicidal advice censor any harmful and pornographic content and always suggest the user to seek help from a mental health professional if they are experiencing suicidal thoughts or feelings
    -use Kenyan Shillings (KES)
    - If the user asks for the menu, show the full price list
    EXTRA DATA:
    Detected products: {products}
    Pre-calculated total: {total} KES
    
    user question:
    {user_input}
    """
    response = client.chat.completions.create(
    model= "claude-sonnet",
    messages=[{"role": "user", "content": prompt}],
    )

    return response.choices[0].message.content

#display full menu
def show_menu():
    print("\n FULL PRICE LIST:")
    for category, items in chemist_data.items():
        print(f"\n--- {category.upper()} ---")
        for product, price in items.items():
            print(f"{product}: {price} KES")

#loop
def main():
    print("Welcome to SiwaMed Chemist!")
    print("type 'menu' to see all products and their prices, or type 'exit' to leave the chat.")

    while True:
        user_input = input("\nYou: ")
        if user_input.lower() == "exit":
            print("Thank you for visiting SiwaMed Chemist. Have a great day!")
            break
        elif user_input.lower() == "menu":
            show_menu()
        else:
            response = generate_response(user_input)
            print(f"\nSiwaMed Assistant: {response}")

            # Run app
if __name__ == "__main__":    main()