
import json
from pathlib import Path

DATASET_DIR = Path(__file__).parent / "dataset"
DATASET_DIR.mkdir(parents=True, exist_ok=True)

examples = {
    "English": [
        ("Explain photosynthesis.", "Green plants use sunlight, water and carbon dioxide to make glucose and release oxygen."),
        ("What is gravity?", "Gravity is the force of attraction between objects that have mass."),
        ("What is the water cycle?", "The water cycle is the continuous movement of water through evaporation, condensation and precipitation."),
        ("What are the three states of matter?", "The three common states of matter are solid, liquid and gas."),
        ("What is evaporation?", "Evaporation is the process in which a liquid changes into a gas from its surface."),
        ("What is force?", "Force is a push or pull that can change an object's motion or shape."),
        ("What is the solar system?", "The solar system consists of the Sun and the objects that orbit it, including eight planets."),
        ("What does the human heart do?", "The human heart pumps blood throughout the body."),
        ("What is electricity?", "Electricity is associated with the presence and movement of electric charges."),
        ("How does sound travel?", "Sound travels through a medium as vibrations or mechanical waves.")
    ],
    "Hindi": [
        ("प्रकाश संश्लेषण क्या है?", "हरे पौधे सूर्य के प्रकाश की सहायता से पानी और कार्बन डाइऑक्साइड से ग्लूकोज़ बनाते हैं और ऑक्सीजन छोड़ते हैं।"),
        ("गुरुत्वाकर्षण क्या है?", "गुरुत्वाकर्षण वह बल है जिसके कारण द्रव्यमान वाली वस्तुएँ एक-दूसरे को आकर्षित करती हैं।"),
        ("जल चक्र क्या है?", "जल चक्र पानी के वाष्पीकरण, संघनन और वर्षा के माध्यम से लगातार घूमने की प्रक्रिया है।"),
        ("पदार्थ की तीन सामान्य अवस्थाएँ कौन-सी हैं?", "पदार्थ की तीन सामान्य अवस्थाएँ ठोस, द्रव और गैस हैं।"),
        ("वाष्पीकरण क्या है?", "वाष्पीकरण वह प्रक्रिया है जिसमें कोई द्रव अपनी सतह से गैस में बदलता है।"),
        ("बल क्या है?", "बल किसी वस्तु पर लगाया गया धक्का या खिंचाव है, जो उसकी गति या आकार बदल सकता है।"),
        ("सौर मंडल क्या है?", "सौर मंडल में सूर्य और उसके चारों ओर परिक्रमा करने वाली वस्तुएँ शामिल हैं, जिनमें आठ ग्रह हैं।"),
        ("मानव हृदय का क्या काम है?", "मानव हृदय पूरे शरीर में रक्त पंप करता है।"),
        ("बिजली क्या है?", "बिजली विद्युत आवेशों की उपस्थिति और गति से संबंधित घटना है।"),
        ("ध्वनि कैसे यात्रा करती है?", "ध्वनि किसी माध्यम में कंपन या यांत्रिक तरंगों के रूप में यात्रा करती है।")
    ],
    "Bhojpuri": [
        ("प्रकाश संश्लेषण का होला?", "प्रकाश संश्लेषण ऊ प्रक्रिया हऽ जवना में हरियर पौधा सूरज के रोशनी, पानी आ कार्बन डाइऑक्साइड से ग्लूकोज बनावेला आ ऑक्सीजन छोड़े ला।"),
        ("गुरुत्वाकर्षण का होला?", "गुरुत्वाकर्षण ऊ बल हऽ जवना से द्रव्यमान वाला चीज एक-दूसरा के अपना ओर खींचेला।"),
        ("जल चक्र का होला?", "जल चक्र ऊ प्रक्रिया हऽ जवना में पानी भाप बनेला, बादर बनेला आ फेर बरखा के रूप में धरती पर लवटेला।"),
        ("पदार्थ के तीन गो आम अवस्था का ह?", "पदार्थ के तीन गो आम अवस्था ठोस, द्रव आ गैस हईं।"),
        ("वाष्पीकरण का होला?", "वाष्पीकरण ऊ प्रक्रिया हऽ जवना में कवनो तरल पदार्थ गरम होखे या सतह से धीरे-धीरे भाप में बदल जाला।"),
        ("बल का होला?", "बल कवनो चीज पर लगावल धक्का चाहे खिंचाव हऽ, जवना से ओकर चाल चाहे आकार बदल सकेला।"),
        ("सौर मंडल का होला?", "सौर मंडल में सूरज आ ओकरा चक्कर लगावे वाला ग्रह आ अउरी खगोलीय चीज शामिल बाड़ी स।"),
        ("मनुष्य के दिल का काम होला?", "मनुष्य के दिल पूरा शरीर में खून पंप करेला।"),
        ("बिजली का ह?", "बिजली विद्युत आवेश के मौजूदगी आ ओकरा गति से जुड़ल घटना हऽ।"),
        ("आवाज कइसे चलेला?", "आवाज हवा, पानी आ ठोस चीज जइसन माध्यम में कंपन के रूप में चलेला।")
    ]
}

for language, records in examples.items():
    filename = language.lower() + ".jsonl"
    path = DATASET_DIR / filename

    with path.open("w", encoding="utf-8") as file:
        for question, answer in records:
            item = {
                "instruction": question,
                "input": "",
                "output": answer,
                "language": language,
                "category": "science",
                "status": "draft"
            }
            file.write(json.dumps(item, ensure_ascii=False) + "\n")

    print(f"{filename}: {len(records)} examples created")

print("Dataset generation complete.")
