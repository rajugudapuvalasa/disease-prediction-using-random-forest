disease_data = {
    "Fungal infection": {
        "symptoms": [
            "Darkening of the skin", "Loss of color", "Peeling", "Rashes", 
            "Small bump", "Deformed toenail", "Itching"
        ],
        "overview": "Any disease caused by a fungus. A fungus that invades the tissue can cause a disease that's confined to the skin, spreads into tissue, bones, and organs, or affects the whole body. Symptoms depend on the area or organ affected but can include skin rash or vaginal infection resulting in abnormal discharge.",
        "rarity": "common",
        "spreads by": "By airborne respiratory droplets (coughs or sneezes).",
        "specialist": {
            "PCP":["Prevents, diagnoses, and treats diseases.",40],
            "OBGYN Doctor": ["Focuses on reproductive health in women and childbirth.",30],
            "Medical Microbiologist":["Focuses on diagnosing and understanding infectious diseases.",30],
            "Dermatologist": ["Specializes in disorders of skin, nails, and hair.",60]
        },
        "treatments": [
            "Treatment consists of self-care and supportive care for symptomatic management.",
            [
                "antifungal medications"
            ]
        ],
        "percentages": [40, 30, 30, 60,50, 20,80]
    },
    "Allergy": {
        "symptoms": [
            "Sneezing", "Runny or stuffy nose", "Itchy or watery eyes",
            "Skin rashes", "Itchy throat or ears", "Swelling",
            "Difficulty breathing", "Anaphylaxis"
        ],
        "overview": "An allergy is a condition in which the immune system reacts abnormally to a substance that is typically harmless to most people. Common allergens include pollen, dust mites, pet dander, certain foods, and insect stings. Symptoms can range from mild to severe, and in some cases, can lead to anaphylaxis.",
        "rarity": "common",
        "spreads by": "Allergies are not contagious. However, allergens can spread through airborne particles, food, or insect stings, leading to allergic reactions. Family history may increase the likelihood of allergies.",
        "specialist": {
            "PCP": ["Provides initial diagnosis and treatment.",90],
            "Allergist/Immunologist": ["Diagnoses and treats allergies, conducts tests, and provides immunotherapy.",90],
            "Pulmonologist": ["Focuses on respiratory allergies, particularly asthma.",80],
            "Dermatologist": ["Specializes in skin allergies such as eczema or hives.",30]
        },
        "treatments": [
            "Avoidance is the most effective treatment, along with medications for symptom management.",
            [
                "antihistamines",
                "nasal corticosteroids",
                "decongestants",
                "immunotherapy (allergy shots)",
                "epinephrine"
            ]
        ],
        "percentages": [90, 90, 80, 30, 70, 20, 20, 20]
    },
    "Hypoglycemia": {
        "symptoms": [
            "Shakiness or dizziness", "Sweating", "Hunger", 
            "Confusion or irritability", "Blurred vision"
        ],
                "overview": "A condition where blood sugar levels drop below the normal range. Often caused by diabetes medications, excessive alcohol, or skipping meals.",
        "rarity": "common",
        "spreads by": "Does not spread person-to-person.",
        "specialist": {
            "Endocrinologist":[ "Specializes in managing diabetes and related conditions.",80],
            "PCP": ["Provides general treatment and monitors overall health.",70]
        },
        "treatments": [
            "Treatment involves restoring blood sugar levels and preventive measures.",
            [
                "consuming sugar-rich foods or drinks",
                "balanced meals",
                "adjusting medications"
            ]
        ],
        "percentages": [80,70,60,50,40]
    },
    "Osteoarthritis": {
        "symptoms": [
            "Joint pain and stiffness", "Swelling around affected joints", 
            "Reduced range of motion", "Grinding sensation during movement"
        ],
                "overview": "A degenerative joint disease causing the breakdown of cartilage in joints. Commonly affects knees, hips, and hands.",
        "rarity": "very common",
        "spreads by": "Does not spread person-to-person.",
        "specialist": {
            "Orthopedic Surgeon": ["Treats severe cases requiring surgery.",90],
            "Rheumatologist": ["Manages arthritis and joint disorders.",60]
        },
        "treatments": [
            "Treatment focuses on pain management and improving mobility.",
            [
                "pain relievers (acetaminophen, NSAIDs)",
                "physical therapy",
                "joint replacement surgery"
            ]
        ],
        "percentages": [90,60,60,50]
    },
    "Arthritis": {
        "symptoms": [
            "Joint pain and swelling", "Stiffness (especially in the morning)", 
            "Redness or warmth around joint", "Decreased range of motion"
        ],
                "overview": "A group of conditions causing inflammation and pain in the joints. Includes types like rheumatoid arthritis, gout, and psoriatic arthritis.",
        "rarity": "very common",
        "spreads by": "Does not spread person-to-person.",
        "specialist": {
            "Rheumatologist": ["Focuses on arthritis and autoimmune conditions.",90],
            "Orthopedic Surgeon": ["Treats advanced cases requiring surgery.",80]
        },
        "treatments": [
            "Treatment depends on the type and severity of arthritis.",
            [
                "pain relievers",
                "anti-inflammatory drugs",
                "disease-modifying antirheumatic drugs (DMARDs)",
                "physical therapy",
                "joint surgery"
            ]
        ],
        "percentages": [90,80,50,40]
    },
    "(vertigo) Paroymsal Positional Vertigo": {
        "symptoms": [
            "Spinning sensation (dizziness)", "Loss of balance or unsteadiness", 
            "Nausea or vomiting", "Lightheadedness"
        ],
                "overview": "A condition causing brief episodes of dizziness due to head movements. Often caused by displaced calcium particles in the inner ear.",
        "rarity": "common",
        "spreads by": "Does not spread person-to-person.",
        "specialist": {
            "ENT Specialist": ["Manages inner ear disorders.",90],
            "Neurologist": ["Diagnoses and treats nervous system conditions.",70]
        },
        "treatments": [
            "Treatment includes specific head movements and medications.",
            [
                "Canalith repositioning maneuvers (Epley maneuver)",
                "antihistamines",
                "anti-nausea drugs"
            ]
        ],
        "percentages": [90,70,60,40]
    },
    "Acne": {
        "symptoms": [
            "Pimples, blackheads, or whiteheads", "Red or tender bumps", 
            "Scarring (in severe cases)"
        ],
                "overview": "A skin condition that occurs when hair follicles become clogged with oil and dead skin cells. Caused by hormonal changes, bacteria, or genetic factors.",
        "rarity": "very common",
        "spreads by": "Does not spread person-to-person.",
        "specialist": {
            "Dermatologist": ["Focuses on skin conditions.",95],
            "Primary Care Provider (PCP)": ["Provides general treatment.",80]
        },
        "treatments": [
            "Treatment aims to reduce oil production and inflammation.",
            [
                "Topical medications: retinoids, benzoyl peroxide.",
                "Oral medications: antibiotics, hormonal treatments, or isotretinoin for severe cases."
            ]
        ],
        "percentages": [95,80,40]
    },
    "Urinary tract infection": {
        "symptoms": [
            "Painful urination (dysuria)", "Frequent urge to urinate", 
            "Blood in urine (hematuria)", "Lower abdominal pain", 
            "Cloudy or foul-smelling urine"
        ],
                "overview": "An infection that affects the urinary system, including the bladder, kidneys, or urethra. Commonly caused by bacteria, particularly Escherichia coli (E. coli).",
        "rarity": "common",
        "spreads by": "Does not spread person-to-person unless there is sexual contact.",
        "specialist": {
            "Urologist": ["Specializes in the urinary tract and male reproductive system.",90],
            "Primary Care Provider (PCP)": ["Provides general treatment and referrals.",80]
        },
        "treatments": [
            "Treatment usually involves antibiotics to eliminate the infection.",
            [
                "Antibiotics: nitrofurantoin, trimethoprim-sulfamethoxazole.",
                "Drinking plenty of fluids to help flush out bacteria."
            ]
        ],
        "percentages": [90,80,40,60,50]
    },
    "Psoriasis": {
        "symptoms": [
            "Red, scaly patches on the skin", "Itching or burning sensations", 
            "Dry, cracked skin that may bleed", "Thickened or ridged nails"
        ],
        "overview": "A chronic autoimmune condition that causes skin cells to multiply rapidly, leading to scaling and inflammation. It commonly affects the scalp, elbows, and knees.",
        "rarity": "common",
        "spreads by": "Does not spread person-to-person.",
        "specialist": {
            "Dermatologist": ["Manages skin conditions, including psoriasis.",90],
            "Primary Care Provider (PCP)": ["Provides general treatment and referral.",80]
        },
        "treatments": [
            "Treatment aims to reduce inflammation and scaling.",
            [
                "Topical treatments: corticosteroids, vitamin D analogs, and coal tar.",
                "Phototherapy or systemic medications for severe cases."
            ]
        ],
        "percentages": [90,80,60,40]
    },
    "Impetigo": {
        "symptoms": [
            "Red sores or blisters (usually around nose or mouth)", 
            "Sores that break open and ooze fluid", "Itching or pain at the infection site", 
            "Crusted yellow or honey-colored scabs"
        ],
                "overview": "A highly contagious bacterial skin infection caused by Streptococcus or Staphylococcus bacteria. It causes red sores that break open and form a crust.",
        "rarity": "common",
        "spreads by": "Spreads through direct contact with sores or contaminated objects.",
        "specialist": {
            "Dermatologist": ["Specializes in skin conditions and infections.",90],
            "Primary Care Provider (PCP)": ["Provides general treatment and referrals.",80]
        },
        "treatments": [
            "Treatment includes antibiotics to clear the infection.",
            [
                "Topical antibiotics: mupirocin or fusidic acid.",
                "Oral antibiotics in severe or widespread cases."
            ]
        ],
        "percentages": [90,80,60,70]
    },
        "GERD": {
        "symptoms": [
            "Heartburn", "Regurgitation", "Chest pain", "Difficulty swallowing", 
            "Chronic cough or sore throat", "Hoarseness or voice changes", 
            "Sensation of a lump in the throat", "Nausea"
        ],
        "overview": "GERD is a chronic digestive disorder where stomach acid or bile irritates the food pipe lining. It occurs when the lower esophageal sphincter (LES) weakens, allowing acid to flow back into the esophagus.",
        "rarity": "common",
        "spreads by": "GERD is not contagious. It occurs due to factors like weakened LES, obesity, diet, or lifestyle habits.",
        "specialist": {
            "PCP": ["Provides initial diagnosis and refers to specialists.",80],
            "Gastroenterologist": ["Specializes in digestive disorders and provides treatment options.",70],
            "Surgeon": ["Performs surgery in severe cases.",30]
        },
        "treatments": [
            "Treatment focuses on lifestyle changes, medications to reduce stomach acid, and, in severe cases, surgery.",
            [
                "antacids",
                "H2 blockers",
                "proton pump inhibitors (PPIs)",
                "prokinetics",
                "fundoplication surgery"
            ]
        ],
        "percentages": [80,70,30,40,30,30,20,40]
    },
    "Chronic cholestasis": {
        "symptoms": [
            "Jaundice", "Itching", "Fatigue", "Dark urine", "Pale stools", 
            "Abdominal pain", "Malabsorption of fat-soluble vitamins", "Weight loss"
        ],
                "overview": "Chronic cholestasis is a condition in which bile flow from the liver is impaired, leading to bile accumulation in the liver and bloodstream. It can result from liver diseases, bile duct obstruction, genetic disorders, or certain medications.",
        "rarity": "Less common, but affects thousands globally, particularly those with liver diseases, autoimmune conditions, or genetic disorders.",
        "spreads by": "Chronic cholestasis is not contagious. It is caused by liver or bile duct issues, which may be genetic, autoimmune, or secondary to other conditions.",
        "specialist": {
            "Primary Care Provider (PCP)": ["Provides initial diagnosis and treatment, and may refer to a gastroenterologist or hepatologist for further management.",80],
            "Gastroenterologist": ["Specializes in digestive and liver diseases, diagnoses cholestasis, and provides medical management.",60],
            "Hepatologist": ["A liver specialist who may provide advanced care, including liver transplant evaluation in severe cases.",60],
            "Surgeon": ["In cases of bile duct obstruction, a surgeon may perform procedures like stent placement or bile duct surgery.",50]
        },
        "treatments": [
            "Treatment aims to improve bile flow and manage symptoms.",
            [
                "Ursodeoxycholic acid (UDCA)",
                "Cholestyramine",
                "Steroids for autoimmune-related cholestasis"
            ]
        ],
        "percentages": [80,60,60,50,40,40,30,30]
    },
    "Drug Reaction": {
        "symptoms": [
            "Itching", "Rash", "Fever", "Swelling", "Breathing difficulty", 
            "Nausea or vomiting"
        ],
                "overview": "Drug reactions are unintended and harmful responses to medications, which can range from mild to severe, involving skin, internal organs, or systemic effects. Symptoms depend on the drug and individual response.",
        "rarity": "More than 1 million cases per year in India.",
        "spreads by": "Does not spread. It is a response to medication.",
        "specialist": {
            "Primary Care Provider (PCP)":[ "Prevents, diagnoses, and treats general conditions.",80],
            "Allergist": ["Focuses on allergic conditions, including drug allergies.",70],
            "Dermatologist": ["Specializes in skin reactions caused by medications.",30],
            "Emergency Medicine Specialist":[ "Manages severe, life-threatening drug reactions.",20]
        },
        "treatments": [
            "Treatment involves discontinuing the medication causing the reaction and symptomatic care.",
            [
                "Antihistamines",
                "Corticosteroids",
                "Epinephrine for severe reactions"
            ]
        ],
        "percentages": [80,70,30,20,20,40]
    },
    "Peptic ulcer diseae": {
        "symptoms": [
            "Burning stomach pain", "Nausea", "Bloating", "Heartburn", "Vomiting"
        ],
                "overview": "Peptic ulcer disease refers to open sores that develop on the inner lining of the stomach or the upper part of the small intestine. It is usually caused by Helicobacter pylori infection or prolonged use of NSAIDs.",
        "rarity": "Common, with over 1 million cases per year in India.",
        "spreads by": "Does not spread person-to-person.",
        "specialist": {
            "Primary Care Provider (PCP)": ["Prevents, diagnoses, and treats general conditions.",80],
            "Gastroenterologist": ["Focuses on digestive system disorders and manages peptic ulcer disease.",70],
            "Dietitian": ["Helps with dietary modifications for management.",50]
        },
        "treatments": [
            "Treatment involves reducing stomach acid and eradicating bacterial infections.",
            [
                "Antacids",
                "Proton pump inhibitors (PPIs)",
                "Antibiotics for H. pylori infection"
            ]
        ],
        "percentages": [80,60,40,50,30]
    },
    "AIDS": {
        "symptoms": [
            "Fever", "Fatigue", "Swollen lymph nodes", "Weight loss", 
            "Night sweats", "Recurrent infections"
        ],
                "overview": "AIDS (Acquired Immunodeficiency Syndrome) is caused by the HIV virus, which attacks the immune system, impairing the body's ability to fight infections. It can lead to severe opportunistic infections and other complications.",
        "rarity": "More than 1 million cases per year in India.",
        "spreads by": "HIV spreads through sexual contact, blood transfusions, sharing needles, or from mother to baby during pregnancy, childbirth, or breastfeeding.",
        "specialist": {
            "Primary Care Provider (PCP)": ["Prevents, diagnoses, and treats general conditions.",80],
            "Infectious Disease Specialist": ["Manages HIV/AIDS and other infectious diseases.",70],
            "Immunologist": ["Specializes in immune system disorders.",50]
        },
        "treatments": [
            "Treatment involves antiretroviral therapy (ART) to control HIV and manage symptoms.",
            [
                "Antiretroviral drugs"
            ]
        ],
        "percentages": [80,70,50,60,40,30]
    },
    "Diabetes ": {
        "symptoms": [
            "Increased thirst", "Frequent urination", "Weight loss", "Fatigue", 
            "Blurred vision", "Slow-healing sores"
        ],
                "overview": "Diabetes is a chronic condition affecting the body's ability to regulate blood sugar levels. It can lead to complications affecting the eyes, kidneys, nerves, and heart.",
        "rarity": "More than 10 million cases per year in India.",
        "spreads by": "Does not spread.",
        "specialist": {
            "Primary Care Provider (PCP)": ["Prevents, diagnoses, and treats general conditions.",80],
            "Endocrinologist": ["Specializes in hormonal and metabolic disorders like diabetes.",80],
            "Dietitian":[ "Helps with diet planning to manage blood sugar levels.",50]
        },
        "treatments": [
            "Treatment involves medications, diet, and exercise to control blood sugar.",
            [
                "Insulin",
                "Oral hypoglycemic agents"
            ]
        ],
        "percentages": [80,80,50,70,40,30]
    },
    "Gastroenteritis": {
        "symptoms": [
            "Diarrhea", "Nausea", "Vomiting", "Abdominal cramps", "Fever", "Dehydration"
        ],
            "overview": "Gastroenteritis is an intestinal infection marked by diarrhea, cramps, nausea, vomiting, and fever. It is commonly caused by viruses, bacteria, or parasites. Symptoms can vary in severity and may lead to dehydration if untreated. Treatments involve rehydration and, in some cases, medication.",
    "rarity": "Common, with more than 1 million cases per year in India.",
    "spreads by": "Gastroenteritis spreads through contaminated food or water and close contact with infected individuals.",
    "specialist": {
        "Primary Care Provider (PCP)": ["Prevents, diagnoses, and treats general conditions, including gastroenteritis.",80],
        "Gastroenterologist": ["Specializes in digestive system disorders, including gastroenteritis.",70],
        "Infectious Disease Specialist": ["Manages infections causing gastroenteritis.",60]
    },
    "treatments": [
        "Treatment consists of rehydration and symptomatic care, such as rest and fluids.",
        [
            "Antidiarrheal drugs",
            "Antibiotics for bacterial infections"
        ]
    ],
        "percentages": [80,70,60,60,50,40]
    },
    "Bronchial Asthma": {
        "symptoms": [
            "Wheezing", "Shortness of breath", "Chest tightness", "Coughing (especially at night)"
        ],
            "overview": "A chronic inflammatory disease of the airways in the lungs. It causes recurrent episodes of wheezing, breathlessness, chest tightness, and coughing.",
    "rarity": "Common, affecting millions globally, particularly in children and those with a family history of asthma or allergies.",
    "spreads by": "Bronchial asthma is not contagious. It is primarily triggered by environmental factors, allergens, or respiratory infections.",
    "specialist": {
        "Pulmonologist": ["Specializes in lung diseases, including asthma, and provides management for symptoms and triggers.",80],
        "Allergist": ["Diagnoses and treats asthma caused by allergic reactions.",70]
    },
    "treatments": [
        "Treatment aims to control asthma symptoms, prevent attacks, and improve lung function.",
        [
            "Inhaled corticosteroids",
            "Short-acting bronchodilators",
            "Long-acting bronchodilators",
            "Leukotriene modifiers"
        ]
    ],
        "percentages": [80,70,60,50]
    },
    "Hypertension ": {
        "symptoms": [
            "Headache", "Dizziness", "Blurred vision", "Chest pain", "Nosebleeds"
        ],
        "overview": "A condition in which the force of blood against artery walls is consistently too high, putting extra strain on the heart and blood vessels.",
    "rarity": "Common, with millions of cases globally. Affects a significant portion of the adult population.",
    "spreads by": "Hypertension is not contagious. It results from factors such as genetics, poor diet, lack of exercise, smoking, and stress.",
    "specialist": {
        "Primary Care Provider (PCP)": ["Diagnoses and manages high blood pressure, prescribing lifestyle changes and medications.",40],
        "Cardiologist": ["Specializes in heart and vascular conditions, providing advanced care for managing hypertension.",30]
    },
    "treatments": [
        "Treatment includes lifestyle changes, medications, and monitoring to manage blood pressure.",
        [
            "Antihypertensives",
            "Diuretics",
            "ACE inhibitors",
            "Calcium channel blockers"
        ]
    ],
        "percentages": [40,30,30,20,15]
    },
    "Migraine": {
        "symptoms": [
            "Throbbing headache", "Nausea", "Sensitivity to light or sound", "Visual disturbances"
        ],
            "overview": "A neurological condition marked by intense headaches, often accompanied by nausea, vomiting, and sensitivity to light or sound. The headaches can last for hours to days.",
    "rarity": "Common, with millions affected globally, particularly among women and those with a family history.",
    "spreads by": "Migraine is not contagious. It is often triggered by environmental factors, hormonal changes, stress, or certain foods.",
    "specialist": {
        "Neurologist": ["Specializes in the diagnosis and treatment of neurological conditions, including migraines.",90],
        "Primary Care Provider (PCP)": ["Provides initial treatment and management for migraine symptoms.",60]
    },
    "treatments": [
        "Treatment aims to relieve symptoms and prevent future attacks.",
        [
            "Pain relievers",
            "Triptans",
            "Beta-blockers",
            "Anticonvulsants"
        ]
    ],
        "percentages": [90,60,70,40]
    },
    "Cervical spondylosis": {
        "symptoms": [
            "Neck pain", "Stiffness", "Headaches", "Tingling or numbness in arms", "Weakness"
        ],
            "overview": "A degenerative condition affecting the discs and joints in the cervical spine (neck), leading to pain and stiffness. It can result in nerve compression in severe cases.",
    "rarity": "Common, especially in older adults. It is related to aging and wear and tear of the cervical spine.",
    "spreads by": "Cervical spondylosis is not contagious. It results from the aging process and repetitive motion or injury to the neck.",
    "specialist": {
        "Orthopedic Surgeon": ["Specializes in bone and spine issues, diagnosing and treating cervical spondylosis.",80],
        "Physiotherapist": ["Helps improve neck mobility and reduce pain through exercises and treatments.",70]
    },
    "treatments": [
        "Treatment focuses on managing pain, improving mobility, and preventing further degeneration.",
        [
            "Pain relievers",
            "Muscle relaxants",
            "Physiotherapy",
            "Surgery (in severe cases)"
        ]
    ],
        "percentages": [80,70,40,30,20]
    },
    "Paralysis (brain hemorrhage)": {
        "symptoms": [
            "Sudden weakness", "Loss of sensation", "Difficulty speaking", 
            "Vision problems", "Seizures"
        ],
            "overview": "Paralysis due to brain hemorrhage occurs when bleeding in the brain affects muscle function. It may result from a stroke or trauma. Symptoms vary depending on the affected brain region. Treatment depends on the severity and cause of the hemorrhage.",
    "rarity": "Common, with more than 1 million cases per year in India.",
    "spreads by": "Does not spread.",
    "specialist": {
        "Neurologist": ["Manages brain and nervous system conditions, including paralysis due to brain hemorrhage.",70],
        "Physiotherapist": ["Aids in physical recovery and mobility after brain hemorrhage-related paralysis.",60]
    },
    "treatments": [
        "Emergency care, surgery, and rehabilitation are part of the treatment plan.",
        [
            "Clot-busting drugs",
            "Drugs to control bleeding"
        ]
    ],
        "percentages": [70,60,40,30,20]
    },
    "Jaundice": {
        "symptoms": [
            "Yellow skin and eyes", "Dark urine", "Pale stools", "Fatigue", "Abdominal pain"
        ],
            "overview": "Jaundice is a condition characterized by yellowing of the skin and eyes due to high bilirubin levels. It can be caused by liver diseases, blocked bile ducts, or other underlying issues. Treatment depends on the underlying cause.",
    "rarity": "Common, with more than 1 million cases per year in India.",
    "spreads by": "Does not spread.",
    "specialist": {
        "Hepatologist": ["Specializes in liver conditions.",90],
        "Gastroenterologist": ["Focuses on digestive system disorders.",60]
    },
    "treatments": [
        "Treatment depends on the underlying cause and may include medications or surgery.",
        [
            "Medications for liver support",
            "Medications to improve bile flow"
        ]
    ],
        "percentages": [90,60,50,60,30]
    },
        "Malaria": {
        "symptoms": [
            "Fever", "Chills", "Sweating", "Headaches", "Muscle aches", "Fatigue"
        ],
            "overview": "Malaria is a mosquito-borne infectious disease caused by Plasmodium parasites. It presents with fever, chills, and muscle aches. Treatment involves antimalarial medications.",
    "rarity": "Common, with more than 1 million cases per year in India.",
    "spreads by": "Spreads through mosquito bites.",
    "specialist": {
        "Infectious Disease Specialist": ["Diagnoses and treats parasitic diseases, including malaria.",95],
        "Primary Care Provider (PCP)": ["Provides general treatment and management of malaria.",90]
    },
    "treatments": [
        "Antimalarial medications such as chloroquine, ACT, or quinine.",
        [
            "Chloroquine",
            "Artemisinin-based combination therapy (ACT)",
            "Quinine"
        ]
    ],
        "percentages": [95,90,80,70,60,50]
    },
    "Chicken pox": {
        "symptoms": [
            "Itchy rash", "Fever", "Fatigue", "Loss of appetite", "Blisters"
        ],
            "overview": "Chickenpox is a contagious viral infection causing an itchy rash with blisters, often mild in children but severe in adults or those with weakened immune systems.",
    "rarity": "Common, with more than 1 million cases per year in India.",
    "spreads by": "Spreads through respiratory droplets and direct contact with the rash.",
    "specialist": {
        "Dermatologist": ["Manages skin conditions caused by chickenpox.",95],
        "Pediatrician": ["Treats children affected by chickenpox.",90]
    },
    "treatments": [
        "Symptom relief, such as antihistamines for itching and antiviral medications.",
        [
            "Acyclovir",
            "Antihistamines"
        ]
    ],
        "percentages": [95,80,70,60,90]
    },
    "Dengue": {
        "symptoms": [
            "High fever", "Severe joint/muscle pain", "Rash", "Headache", "Bleeding gums"
        ],
            "overview": "Dengue is a mosquito-borne viral disease that causes high fever, severe joint pain, and rash. In severe cases, it can progress to dengue hemorrhagic fever or shock syndrome.",
    "rarity": "Common, with more than 1 million cases per year in India.",
    "spreads by": "Spreads through mosquito bites, specifically Aedes mosquitoes.",
    "specialist": {
        "Infectious Disease Specialist": ["Manages viral infections like dengue.",95],
        "Primary Care Provider (PCP)": ["Provides supportive care for dengue patients.",90]
    },
    "treatments": [
        "Supportive treatment focusing on hydration and symptom management.",
        [
            "Pain relievers like acetaminophen"
        ]
    ],
        "percentages": [95,90,70,80,30]
    },
    "Typhoid": {
        "symptoms": [
            "High fever", "Abdominal pain", "Diarrhea or constipation", "Weakness"
        ],
        "overview": "Typhoid is a bacterial infection caused by Salmonella typhi, typically spread through contaminated food or water. It causes high fever, abdominal pain, and digestive issues.",
    "rarity": "Common, with more than 1 million cases per year in India.",
    "spreads by": "Spreads through ingestion of contaminated food or water.",
    "specialist": {
        "Infectious Disease Specialist": ["Diagnoses and treats bacterial infections like typhoid.",90],
        "Gastroenterologist": ["Focuses on digestive system conditions like typhoid.",70]
    },
    "treatments": [
        "Antibiotics and hydration are the main treatment options.",
        [
            "Ciprofloxacin",
            "Azithromycin"
        ]
    ],
        "percentages": [90,70,60,80]
    },
    "hepatitis A": {
        "symptoms": [
            "Jaundice", "Fatigue", "Nausea", "Vomiting", "Abdominal pain"
        ],
            "overview": "A highly contagious liver infection caused by the hepatitis A virus (HAV). Symptoms include jaundice, fatigue, and abdominal pain. Usually self-limiting but can be severe in some cases.",
    "rarity": "Common, with more than 1 million cases per year in India.",
    "spreads by": "Spreads through ingestion of contaminated food or water.",
    "specialist": {
        "Hepatologist": ["Manages liver-related conditions.",90],
        "Gastroenterologist": ["Focuses on digestive system disorders.",80]
    },
    "treatments": [
        "Treatment is supportive, focusing on hydration and symptom management.",
        [
            "Intravenous (IV) fluids for hydration",
            "Antiemetics for nausea",
            "Rest and proper nutrition to aid recovery",
            "Avoidance of alcohol and medications that can damage the liver"
        ]
    ],
        "percentages": [90,80,70,50,40]
    },
    "Hepatitis B": {
        "symptoms": [
            "Jaundice", "Abdominal pain", "Fatigue", "Dark urine", "Nausea"
        ],
            "overview": "A serious liver infection caused by the hepatitis B virus (HBV). It can lead to chronic liver disease, including cirrhosis and liver cancer. Symptoms include jaundice, fatigue, and abdominal pain.",
    "rarity": "Common, with more than 1 million cases per year in India.",
    "spreads by": "Spreads through blood, sexual contact, and perinatal transmission.",
    "specialist": {
        "Hepatologist": ["Focuses on liver diseases.",80],
        "Gastroenterologist": ["Treats digestive system issues.",70]
    },
    "treatments": [
        "Treatment depends on whether the infection is acute or chronic.",
        [
            "Antiviral drugs like entecavir",
            "Tenofovir",
            "Lamivudine",
            "Adefovir dipivoxil",
            "In severe cases, liver transplant may be required",
            "Interferon therapy for chronic hepatitis B"
        ]
    ],
        "percentages": [80,70,60,50,40]
    },
    "Hepatitis C": {
        "symptoms": [
            "Fatigue", "Jaundice", "Nausea", "Loss of appetite", "Abdominal pain"
        ],
            "overview": "A viral infection causing inflammation of the liver, potentially leading to serious liver damage. Caused by the hepatitis C virus (HCV).",
    "rarity": "Common, with more than 1 million cases per year in India.",
    "spreads by": "Spreads through blood contact.",
    "specialist": {
        "Hepatologist": ["Specializes in liver conditions.",70],
        "Infectious Disease Specialist": ["Treats viral infections.",60]
    },
    "treatments": [
        "Treatment includes antiviral medications.",
        [
            "Direct-acting antivirals (DAAs)",
            "Sofosbuvir",
            "Ledipasvir",
            "Daclatasvir",
            "Velpatasvir",
            "Paritaprevir",
            "Ritonavir"
        ]
    ],
        "percentages": [70,60,50,40,30]
    },
    "Hepatitis D": {
        "symptoms": [
            "Jaundice", "Abdominal pain", "Fatigue", "Swelling in legs/abdomen"
        ],
            "overview": "A liver infection caused by the hepatitis D virus (HDV), which only occurs in people with hepatitis B. Leads to severe liver disease and complications.",
    "rarity": "Rare, requires hepatitis B infection to occur.",
    "spreads by": "Through contact with infected blood.",
    "specialist": {
        "Hepatologist": ["Manages liver diseases.",80],
        "Infectious Disease Specialist": ["Diagnoses and treats viral infections.",70]
    },
    "treatments": [
        "Treatment is challenging but focuses on managing symptoms.",
        [
            "Pegylated interferon",
            "Lamivudine",
            "Adefovir dipivoxil",
            "Nucleos(t)ide analogs for hepatitis B",
            "Liver transplant in advanced cases"
        ]
    ],
        "percentages": [80,70,60,40]
    },
    "Hepatitis E": {
        "symptoms": [
            "Jaundice", "Fatigue", "Nausea", "Abdominal pain"
        ],
            "overview": "A liver infection caused by the hepatitis E virus (HEV), commonly spread through contaminated water. Usually self-limiting but severe in pregnant women.",
    "rarity": "Common, with more than 1 million cases per year in India.",
    "spreads by": "Through consumption of contaminated water.",
    "specialist": {
        "Hepatologist": ["Focuses on liver disorders.",90],
        "Gastroenterologist": ["Manages digestive system issues.",80]
    },
    "treatments": [
        "Treatment is supportive, focusing on hydration and rest.",
        [
            "Intravenous fluids for dehydration",
            "Anti-nausea medications",
            "Avoidance of alcohol and liver-damaging substances",
            "Monitoring for liver failure in pregnant women"
        ]
    ],
        "percentages": [90,80,70,40]
    },
    "Alcoholic hepatitis": {
        "symptoms": [
            "Jaundice", "Abdominal pain", "Fatigue", "Loss of appetite"
        ],
            "overview": "Liver inflammation caused by excessive alcohol consumption. It can lead to cirrhosis or liver failure over time.",
    "rarity": "Common, with more than 1 million cases per year in India.",
    "spreads by": "Does not spread person-to-person.",
    "specialist": {
        "Hepatologist": ["Manages liver-related conditions.",80],
        "Addiction Specialist": ["Helps with alcohol cessation.",60]
    },
    "treatments": [
        "Treatment includes abstinence from alcohol and medication.",
        [
            "Medications like corticosteroids may be used.",
            "In severe cases, liver transplant may be considered."
        ]
    ],
        "percentages": [80,60,60,50]
    },
    "Tuberculosis": {
        "symptoms": [
            "Persistent cough", "Fever", "Night sweats", "Weight loss"
        ],
            "overview": "A potentially serious bacterial infection caused by Mycobacterium tuberculosis, affecting the lungs or other parts of the body. It spreads through airborne droplets.",
    "rarity": "Common, with more than 1 million cases per year in India.",
    "spreads by": "Inhalation of airborne droplets from an infected person.",
    "specialist": {
        "Pulmonologist": ["Treats lung diseases.",90],
        "Infectious Disease Specialist": ["Manages bacterial infections.",80]
    },
    "treatments": [
        "Treatment includes a long course of antibiotics.",
        [
            "Isoniazid",
            "Rifampin",
            "Ethambutol",
            "Pyrazinamide"
        ]
    ],
        "percentages": [90,80,70,60]
    },
    "Common Cold": {
        "symptoms": [
            "Sneezing", "Runny or stuffy nose", "Sore throat", "Cough", "Mild fever"
        ],
            "overview": "A viral infection of the nose and throat, caused by various viruses like rhinoviruses. It is very common and typically resolves within a week.",
    "rarity": "Very common, millions of cases per year in India.",
    "spreads by": "Airborne droplets (sneezing, coughing) or direct contact with contaminated surfaces.",
    "specialist": {
        "Primary Care Provider (PCP)": ["Treats general illnesses.",90],
        "ENT Specialist": ["Focuses on ear, nose, and throat issues.",90]
    },
    "treatments": [
        "Treatment focuses on symptom relief.",
        [
            "Rest",
            "Hydration",
            "Over-the-counter medications like decongestants"
        ]
    ],
        "percentages": [90,90,70,60,30]
    },
    "Pneumonia": {
        "symptoms": [
            "Fever", "Chills", "Shortness of breath", "Chest pain", "Cough with phlegm"
        ],
        "overview": "A lung infection causing inflammation of the air sacs, which may fill with fluid or pus. It can be caused by bacteria, viruses, or fungi.",
    "rarity": "Common, with more than 1 million cases per year in India.",
    "spreads by": "Airborne droplets from coughing or sneezing.",
    "specialist": {
        "Pulmonologist": ["Treats lung diseases.",80],
        "Infectious Disease Specialist": ["Manages infections.",70]
    },
    "treatments": [
        "Treatment depends on the cause (bacterial, viral, or fungal).",
        [
            "Antibiotics for bacterial pneumonia.",
            "Antifungal or antiviral medications if needed."
        ]
    ],
        "percentages": [80,70,60,50,80]
    },
    "Dimorphic hemorrhoids(piles)": {
        "symptoms": [
            "Rectal bleeding", "Pain or discomfort", "Itching or irritation", "Swelling"
        ],
            "overview": "Swollen veins in the lower rectum or anus that cause discomfort and bleeding. Can result from factors like constipation or sitting for long periods.",
    "rarity": "Common, with millions of cases per year in India.",
    "spreads by": "Does not spread person-to-person.",
    "specialist": {
        "Gastroenterologist": ["Focuses on digestive system issues.",80],
        "General Surgeon": ["Performs hemorrhoid surgeries.",70]
    },
    "treatments": [
        "Treatment includes dietary changes, medications, or surgery.",
        [
            "Fiber supplements",
            "Stool softeners",
            "Creams to reduce swelling",
            "Severe cases may require rubber band ligation or hemorrhoidectomy."
        ]
    ],
        "percentages": [80,70,50,40]
    },
    "Heart attack": {
        "symptoms": [
            "Chest pain or discomfort", "Shortness of breath", 
            "Pain in arms/back/neck/jaw", "Nausea or lightheadedness"
        ],
            "overview": "A medical emergency where blood flow to the heart is blocked, causing heart muscle damage. Requires immediate medical attention to restore blood flow.",
    "rarity": "Common, with more than 1 million cases per year in India.",
    "spreads by": "Does not spread person-to-person.",
    "specialist": {
        "Cardiologist": ["Treats heart-related conditions.",90],
        "Emergency Physician": ["Provides acute care in emergencies.",80]
    },
    "treatments": [
        "Treatment includes restoring blood flow and preventing complications.",
        [
            "Aspirin",
            "Blood thinners",
            "Beta-blockers",
            "Procedures like angioplasty, stenting, or bypass surgery."
        ]
    ],
        "percentages": [90,80,60,40]
    },
    "Varicose veins": {
        "symptoms": [
            "Swollen, twisted veins visible under skin", "Leg pain or discomfort", 
            "Swelling in lower legs"
        ],
                "overview": "Enlarged, twisted veins commonly found in the legs caused by weakened valves or walls in the veins.",
        "rarity": "Common, with millions of cases per year in India.",
        "spreads by": "Does not spread person-to-person.",
        "specialist": {
            "Vascular Surgeon": ["Treats vein-related conditions.",95],
            "General Physician": ["Manages mild cases.",80]
        },
        "treatments": [
            "Treatment includes lifestyle changes, compression stockings, or surgery.",
            [
                "Sclerotherapy",
                "Laser therapy",
                "Vein stripping"
            ]
        ],
        "percentages": [95,80,60]
    },
    "Hypothyroidism": {
        "symptoms": [
            "Fatigue", "Weight gain", "Cold sensitivity", "Dry skin", "Hair thinning"
        ],
                "overview": "A condition where the thyroid gland doesn’t produce enough thyroid hormones.",
        "rarity": "Common, with millions of cases per year in India.",
        "spreads by": "Does not spread person-to-person.",
        "specialist": {
            "Endocrinologist": ["Specializes in hormonal disorders.",80],
            "Primary Care Provider (PCP)": ["Provides general treatment.",70]
        },
        "treatments": [
            "Treatment involves hormone replacement therapy.",
            [
                "Levothyroxine"
            ]
        ],
        "percentages": [80,70,60,50,40]
    },
    "Hyperthyroidism": {
        "symptoms": [
            "Weight loss despite increased appetite", "Rapid or irregular heartbeat", 
            "Nervousness/anxiety/irritability", "Tremors in hands or fingers", 
            "Heat intolerance/sweating"
        ],
                "overview": "A condition where the thyroid gland produces excessive thyroid hormones, caused by conditions like Graves' disease, thyroid nodules, or inflammation.",
        "rarity": "More than 1 million cases per year in India.",
        "spreads by": "Does not spread person-to-person.",
        "specialist": {
            "Endocrinologist": ["Manages thyroid disorders.",70],
            "Primary Care Provider (PCP)": ["Provides general treatment and referral.",60]
        },
        "treatments": [
            "Treatment aims to reduce thyroid hormone levels.",
            [
                "Antithyroid drugs (methimazole, propylthiouracil)",
                "Radioactive iodine therapy",
                "Surgery in severe cases"
            ]
        ],  
        "percentages": [70,60,60,40,50]
    }
}






'''experts_by_disease_with_percentages = {
    "Fungal Infection": {
        "PCP": 40, 
        "OBGYN Doctor": 30, 
        "Medical Microbiologist": 30, 
        "Dermatologist": 60
    },
    "Allergy": {
        "PCP": 90, 
        "Allergist/Immunologist": 90, 
        "Pulmonologist": 80, 
        "Dermatologist": 30
    },
    "Hypoglycemia": {
        "Endocrinologist": 80, 
        "PCP": 70
    },
    "Osteoarthritis": {
        "Orthopedic Surgeon": 90, 
        "Rheumatologist": 60
    },
    "Arthritis": {
        "Rheumatologist": 90, 
        "Orthopedic Surgeon": 80
    },
    "(vertigo) Paroymsal Positional Vertigo": {
        "ENT Specialist": 90, 
        "Neurologist": 70
    },
    "Acne": {
        "Dermatologist": 95, 
        "Primary Care Provider (PCP)": 80
    },
    "Urinary Tract Infection (UTI)": {
        "Urologist": 90, 
        "PCP": 80
    },
    "Psoriasis": {
        "Dermatologist": 90, 
        "PCP": 80
    },
    "Impetigo": {
        "Dermatologist": 90, 
        "PCP": 80
    },
    "GERD (Gastroesophageal Reflux Disease)": {
        "PCP": 80, 
        "Gastroenterologist": 70, 
        "Surgeon": 30
    },
    "Chronic Cholestasis": {
        "PCP": 80, 
        "Gastroenterologist": 60, 
        "Hepatologist": 60, 
        "Surgeon": 50
    },
    "Drug Reaction": {
        "PCP": 80, 
        "Allergist": 70, 
        "Dermatologist": 30, 
        "Emergency Medicine Specialist": 20
    },
    "Peptic Ulcer Disease": {
        "PCP": 80, 
        "Gastroenterologist": 60, 
        "Dietitian": 40
    },
    "AIDS (Acquired Immunodeficiency Syndrome)": {
        "PCP": 80, 
        "Infectious Disease Specialist": 70, 
        "Immunologist": 50
    },
    "Diabetes": {
        "PCP": 80, 
        "Endocrinologist": 80, 
        "Dietitian": 50
    },
    "Gastroenteritis": {
        "PCP": 80, 
        "Gastroenterologist": 70, 
        "Infectious Disease Specialist": 60
    },
    "Bronchial Asthma": {
        "Pulmonologist": 80, 
        "Allergist": 70
    },
    "Hypertension": {
        "PCP": 40, 
        "Cardiologist": 30
    },
    "Migraine": {
        "Neurologist": 90, 
        "PCP": 60
    },
    "Cervical Spondylosis": {
        "Orthopedic Surgeon": 80, 
        "Physiotherapist": 70
    },
    "Paralysis (Brain Hemorrhage)": {
        "Neurologist": 70, 
        "Physiotherapist": 60
    },
    "Jaundice": {
        "Hepatologist": 90, 
        "Gastroenterologist": 60
    },
    "Malaria": {
        "Infectious Disease Specialist": 95, 
        "PCP": 90
    },
    "Chickenpox": {
        "Dermatologist": 95, 
        "Pediatrician": 80
    },
    "Dengue": {
        "Infectious Disease Specialist": 95, 
        "PCP": 90
    },
    "Typhoid": {
        "Infectious Disease Specialist": 90, 
        "Gastroenterologist": 70
    },
    "Hepatitis A": {
        "Hepatologist": 90, 
        "Gastroenterologist": 80
    },
    "Hepatitis B": {
        "Hepatologist": 80, 
        "Gastroenterologist": 70
    },
    "Hepatitis C": {
        "Hepatologist": 70, 
        "Infectious Disease Specialist": 60
    },
    "Hepatitis D": {
        "Hepatologist": 80, 
        "Infectious Disease Specialist": 70
    },
    "Hepatitis E": {
        "Hepatologist": 90, 
        "Gastroenterologist": 80
    },
    "Alcoholic Hepatitis": {
        "Hepatologist": 80, 
        "Addiction Specialist": 60
    },
    "Tuberculosis (TB)": {
        "Pulmonologist": 90, 
        "Infectious Disease Specialist": 80
    },
    "Common Cold": {
        "PCP": 90, 
        "ENT Specialist": 90
    },
    "Pneumonia": {
        "Pulmonologist": 80, 
        "Infectious Disease Specialist": 70
    },
    "Dimorphic Hemorrhoids (Piles)": {
        "Gastroenterologist": 80, 
        "General Surgeon": 70
    },
    "Heart Attack": {
        "Cardiologist": 90, 
        "Emergency Physician": 80
    },
    "Varicose Veins": {
        "Vascular Surgeon": 95, 
        "General Physician": 80
    },
    "Hypothyroidism": {
        "Endocrinologist": 80, 
        "PCP": 70
    },
    "Hyperthyroidism": {
        "Endocrinologist": 70, 
        "PCP": 60
    }
}
'''