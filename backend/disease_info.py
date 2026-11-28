
DISEASE_DATABASE = {

    # ==================================================
    # GRAPES
    # ==================================================

    "Grapes___Downy_Mildew": {
        "crop": "Grapes",
        "disease": "Downy Mildew",
        "scientific_name": "Plasmopara viticola",

        "description": (
            "Downy mildew is a disease of grapevines that affects "
            "leaves, shoots, flowers and young berries."
        ),

        "symptoms": [
            "Yellow, oily-looking spots on the upper leaf surface.",
            "White, downy growth on the lower leaf surface.",
            "Leaves may turn brown, dry and fall prematurely.",
            "Young shoots and grape bunches may also be affected."
        ],

        "possible_causes": [
            "High humidity and prolonged leaf wetness.",
            "Rain and moisture that help the pathogen spread.",
            "Poor air circulation within dense plant canopies."
        ],

        "prevention": [
            "Maintain good air circulation.",
            "Remove infected plant material.",
            "Maintain good field drainage.",
            "Avoid unnecessary overhead irrigation."
        ],

        "management": [
            "Inspect grape leaves regularly.",
            "Remove infected plant parts where practical.",
            "Improve airflow through appropriate pruning.",
            "Seek local agricultural guidance if the disease continues."
        ],

        "organic_control": [
            "Maintain vineyard sanitation.",
            "Remove fallen infected leaves and plant debris.",
            "Use locally approved biological control products "
            "with agricultural expert guidance."
        ],

        "chemical_control": (
            "Consult a local agricultural officer for a fungicide "
            "registered for grape downy mildew in your area. "
            "Follow its label and pre-harvest interval."
        ),

        "important_note": (
            "AI predictions are preliminary. Confirm the disease "
            "with an agricultural expert before applying treatment."
        )
    },

       
    # ==================================================
    # GRAPES - BACTERIAL LEAF SPOT
    # ==================================================

    "Grapes___Bacterial_Leaf_Spot": {
        "crop": "Grapes",
        "disease": "Bacterial Leaf Spot",
        "scientific_name": "Xanthomonas spp.",

        "description": (
            "Bacterial leaf spot is a bacterial disease that can "
            "affect grapevine leaves and other green plant parts."
        ),

        "symptoms": [
            "Small dark brown or black spots on leaves.",
            "Spots may develop yellow areas around them.",
            "Affected leaf tissue may become dry or damaged.",
            "Severe infection may cause premature leaf fall."
        ],

        "possible_causes": [
            "Bacterial infection.",
            "Wet weather and prolonged leaf moisture.",
            "Spread through infected planting material or contaminated tools."
        ],

        "prevention": [
            "Use healthy and disease-free planting material.",
            "Maintain good air circulation between vines.",
            "Avoid unnecessary overhead irrigation.",
            "Clean pruning tools regularly.",
            "Remove infected plant debris."
        ],

        "management": [
            "Inspect leaves and shoots regularly.",
            "Remove severely infected plant parts where practical.",
            "Avoid working with wet plants.",
            "Maintain vineyard sanitation.",
            "Seek confirmation from a local agricultural expert."
        ],

        "organic_control": [
            "Remove and safely dispose of infected plant debris.",
            "Maintain good field hygiene.",
            "Use only locally approved biological products "
            "under agricultural expert guidance."
        ],

        "chemical_control": (
            "Consult a local agricultural officer for suitable "
            "registered products. Follow product label instructions "
            "and recommended safety precautions."
        ),

        "important_note": (
            "AI predictions are preliminary. Confirm the disease "
            "with an agricultural expert before applying treatment."
        )
    },


    # ==================================================
    # GRAPES - POWDERY MILDEW
    # ==================================================

    "Grapes___Powdery_Mildew": {
        "crop": "Grapes",
        "disease": "Powdery Mildew",
        "scientific_name": "Erysiphe necator",

        "description": (
            "Powdery mildew is a fungal disease of grapevines that can "
            "affect leaves, shoots, flowers and developing berries."
        ),

        "symptoms": [
            "White or grey powder-like patches on leaf surfaces.",
            "Powdery fungal growth may appear on young shoots and berries.",
            "Affected leaves may become curled, distorted or yellow.",
            "Infected berries may stop growing, split or develop damaged skin."
        ],

        "possible_causes": [
            "Infection by the powdery mildew fungus Erysiphe necator.",
            "Favourable warm conditions and suitable humidity.",
            "Dense vine canopies with limited air movement.",
            "Infected buds or plant material can contribute to disease carryover."
        ],

        "prevention": [
            "Maintain an open canopy through suitable pruning and training.",
            "Provide adequate spacing and air circulation between vines.",
            "Inspect leaves, shoots and bunches regularly.",
            "Remove infected plant material where practical.",
            "Use healthy planting material."
        ],

        "management": [
            "Check both sides of leaves and inspect young shoots and grape bunches.",
            "Remove severely affected plant parts where practical.",
            "Improve canopy airflow with appropriate vineyard management.",
            "Monitor the vineyard regularly, especially during favourable weather.",
            "Seek confirmation and local management advice from an agricultural expert."
        ],

        "organic_control": [
            "Maintain vineyard sanitation and remove infected plant debris.",
            "Use only locally approved biological or other organic products "
            "labelled for grape powdery mildew.",
            "Follow product directions and obtain local agricultural guidance."
        ],

        "chemical_control": (
            "If treatment is needed, consult a local agricultural officer "
            "for a fungicide registered for grape powdery mildew in your area. "
            "Follow the product label, safety precautions, resistance-management "
            "guidance and pre-harvest interval."
        ),

        "important_note": (
            "Powdery mildew can resemble other leaf disorders. AI predictions "
            "are preliminary; confirm the disease with an agricultural expert "
            "before applying treatment."
        )
    },


    # ==================================================
    # GRAPES - HEALTHY LEAVES
    # ==================================================

    "Grapes___Healthy_Leaves": {
        "crop": "Grapes",
        "disease": "Healthy Leaves",
        "scientific_name": "No disease detected by the model",

        "description": (
            "The model classified the uploaded grape leaf as healthy. "
            "The image appears similar to healthy grape leaf examples "
            "learned by the model, but this does not guarantee that the "
            "entire vine is free from disease or pests."
        ),

        "symptoms": [
            "The leaf appears generally green and intact.",
            "No clear disease lesions or widespread yellowing may be visible.",
            "Leaf shape and surface may appear normal for the vine.",
            "A healthy classification does not rule out early or hidden symptoms."
        ],

        "possible_causes": [
            "The uploaded image is most similar to the healthy grape leaf class "
            "learned by the model.",
            "No specific disease cause is indicated by a healthy prediction."
        ],

        "prevention": [
            "Use healthy planting material.",
            "Inspect leaves regularly, including their undersides.",
            "Maintain suitable irrigation and avoid waterlogging.",
            "Provide appropriate vine spacing and good air circulation.",
            "Maintain balanced soil nutrition and vineyard sanitation."
        ],

        "management": [
            "Continue routine monitoring throughout the growing season.",
            "Check for new spots, powdery growth, yellowing or pest activity.",
            "Remove damaged or decaying plant material where practical.",
            "Maintain suitable canopy management and field hygiene.",
            "Seek local agricultural advice if symptoms appear."
        ],

        "organic_control": [
            "Maintain soil health with suitable organic matter.",
            "Remove weeds and manage fallen plant debris.",
            "Conserve beneficial insects and use integrated pest management.",
            "Use only locally approved products when a specific problem is identified."
        ],

        "chemical_control": (
            "No disease-specific chemical treatment is indicated by this healthy "
            "classification. Do not apply pesticides solely because of an AI result. "
            "If symptoms or pests are observed, seek local agricultural advice "
            "and use only products registered for the identified problem and crop."
        ),

        "important_note": (
            "A healthy prediction is not a guarantee that the vine is disease-free. "
            "Model confidence is not a field diagnosis. Inspect the whole vine and "
            "obtain expert advice if symptoms are present."
        )
    },


    # ==================================================
    # TOMATO - BACTERIAL SPOT
    # ==================================================

    "Tomato___Bacterial_spot": {
        "crop": "Tomato",
        "disease": "Bacterial Spot",
        "scientific_name": "Xanthomonas spp.",

        "description": (
            "Bacterial spot is a bacterial disease affecting "
            "tomato leaves and fruits."
        ),

        "symptoms": [
            "Small brown, water-soaked leaf spots.",
            "Yellow halos may surround leaf spots.",
            "Older leaves may dry and fall.",
            "Small water-soaked and scabby spots on green fruits."
        ],

        "possible_causes": [
            "Infected seeds or plant material.",
            "Rain splash spreading bacteria.",
            "High humidity and persistent leaf wetness."
        ],

        "prevention": [
            "Use disease-free seeds and seedlings.",
            "Avoid working among wet plants.",
            "Maintain good field sanitation.",
            "Avoid unnecessary overhead irrigation."
        ],

        "management": [
            "Remove severely affected plant parts.",
            "Dispose of infected crop debris safely.",
            "Avoid moving from infected to healthy plants without cleaning tools.",
            "Seek agricultural advice for field-level management."
        ],

        "organic_control": [
            "Maintain field hygiene.",
            "Remove infected plant debris.",
            "Use only locally approved biological products."
        ],

        "chemical_control": (
            "Consult an agricultural officer about locally registered "
            "bacterial disease management products. Use only products "
            "approved for tomato and follow their labels."
        ),

        "important_note": (
            "Confirm bacterial infection before treatment. "
            "AI image classification alone cannot confirm the pathogen."
        )
    },


    # ==================================================
    # TOMATO - EARLY BLIGHT
    # ==================================================

    "Tomato___Early_blight": {
        "crop": "Tomato",
        "disease": "Early Blight",
        "scientific_name": "Alternaria solani",

        "description": (
            "Early blight is a fungal disease that commonly affects "
            "older tomato leaves, stems and fruits."
        ),

        "symptoms": [
            "Brown spots with concentric rings.",
            "Yellowing around infected leaf areas.",
            "Older leaves may dry and fall.",
            "Dark concentric lesions may develop on fruits."
        ],

        "possible_causes": [
            "Infected crop debris.",
            "Infected seeds or planting material.",
            "Warm and humid weather.",
            "Rain splash and wind spreading fungal spores."
        ],

        "prevention": [
            "Use healthy seeds and seedlings.",
            "Practice crop rotation with non-host crops.",
            "Remove infected plant debris.",
            "Avoid prolonged leaf wetness."
        ],

        "management": [
            "Remove affected lower leaves where practical.",
            "Dispose of infected plant debris safely.",
            "Maintain balanced crop nutrition.",
            "Monitor plants regularly."
        ],

        "organic_control": [
            "Maintain field sanitation.",
            "Use approved biological control products where suitable.",
            "Remove infected leaves and debris."
        ],

        "chemical_control": (
            "Consult local agricultural guidance for an approved "
            "fungicide against tomato early blight. Follow label "
            "instructions and resistance-management guidance."
        ),

        "important_note": (
            "Confirm the disease before applying fungicides."
        )
    },


    # ==================================================
    # TOMATO - LATE BLIGHT
    # ==================================================

    "Tomato___Late_blight": {
        "crop": "Tomato",
        "disease": "Late Blight",
        "scientific_name": "Phytophthora infestans",

        "description": (
            "Late blight is a destructive disease that can rapidly "
            "damage tomato leaves, stems and fruits."
        ),

        "symptoms": [
            "Water-soaked dark lesions on leaves.",
            "Rapid browning and drying of affected leaves.",
            "White growth may appear near lesion margins in humid weather.",
            "Dark brown lesions and soft rot on fruits."
        ],

        "possible_causes": [
            "Infected plant debris.",
            "Cool, humid and wet weather.",
            "Extended leaf wetness from rain or fog.",
            "Spread of spores through wind and water."
        ],

        "prevention": [
            "Maintain proper field drainage.",
            "Avoid excessive overhead irrigation.",
            "Remove infected plant debris.",
            "Inspect crops frequently during wet weather."
        ],

        "management": [
            "Remove severely infected plants where necessary.",
            "Avoid moving infected plant material through healthy fields.",
            "Maintain proper spacing and airflow.",
            "Seek immediate agricultural advice when disease spreads rapidly."
        ],

        "organic_control": [
            "Maintain field sanitation.",
            "Remove infected plant material safely.",
            "Use only locally approved biological products."
        ],

        "chemical_control": (
            "Consult an agricultural officer for an approved late blight "
            "management product. Follow its label, safety precautions "
            "and resistance-management recommendations."
        ),

        "important_note": (
            "Late blight can spread quickly. Seek prompt expert "
            "confirmation and management advice."
        )
    },


    # ==================================================
    # TOMATO - LEAF MOLD
    # ==================================================

    "Tomato___Leaf_Mold": {
        "crop": "Tomato",
        "disease": "Leaf Mold",
        "scientific_name": "Passalora fulva",

        "description": (
            "Leaf mold is a fungal disease of tomato plants that mainly "
            "affects foliage, especially under humid conditions."
        ),

        "symptoms": [
            "Pale green or yellow patches on upper leaf surfaces.",
            "Olive-green to brown fungal growth underneath leaves.",
            "Leaves may curl and dry.",
            "Severe infection can cause premature leaf fall."
        ],

        "possible_causes": [
            "High relative humidity.",
            "Poor air circulation.",
            "Prolonged leaf wetness.",
            "Infected crop residues or planting material."
        ],

        "prevention": [
            "Maintain good airflow between plants.",
            "Avoid excessive humidity around plants.",
            "Use healthy planting material.",
            "Remove infected leaves and plant debris."
        ],

        "management": [
            "Remove severely affected leaves.",
            "Improve greenhouse or field ventilation.",
            "Avoid wetting foliage during irrigation.",
            "Monitor plants regularly."
        ],

        "organic_control": [
            "Maintain good plant hygiene.",
            "Remove infected plant debris.",
            "Use approved biological products where appropriate."
        ],

        "chemical_control": (
            "If necessary, consult an agricultural officer for a "
            "registered fungicide suitable for tomato leaf mold."
        ),

        "important_note": (
            "Confirm leaf mold before selecting a treatment."
        )
    },


    # ==================================================
    # TOMATO - SEPTORIA LEAF SPOT
    # ==================================================

    "Tomato___Septoria_leaf_spot": {
        "crop": "Tomato",
        "disease": "Septoria Leaf Spot",
        "scientific_name": "Septoria lycopersici",

        "description": (
            "Septoria leaf spot is a fungal disease that mainly "
            "affects tomato leaves and can cause severe defoliation."
        ),

        "symptoms": [
            "Small circular spots with grey centres.",
            "Dark margins around leaf spots.",
            "Small dark fungal structures inside lesions.",
            "Leaves may become severely damaged and fall."
        ],

        "possible_causes": [
            "Infected crop debris.",
            "High humidity.",
            "Rain splash spreading fungal spores.",
            "Prolonged leaf wetness."
        ],

        "prevention": [
            "Remove infected plant debris.",
            "Maintain proper spacing between plants.",
            "Avoid overhead watering.",
            "Practice crop rotation."
        ],

        "management": [
            "Remove affected leaves carefully.",
            "Dispose of infected plant debris.",
            "Avoid working among wet plants.",
            "Monitor lower leaves for early symptoms."
        ],

        "organic_control": [
            "Maintain field sanitation.",
            "Use healthy planting material.",
            "Use locally approved biological products where suitable."
        ],

        "chemical_control": (
            "Consult local agricultural experts for a registered "
            "fungicide suitable for Septoria leaf spot in tomato."
        ),

        "important_note": (
            "Confirm the disease before selecting chemical treatment."
        )
    },


    # ==================================================
    # TOMATO - SPIDER MITES
    # ==================================================

    "Tomato___Spider_mites_Two_spotted_spider_mite": {
        "crop": "Tomato",
        "disease": "Two-Spotted Spider Mite",
        "scientific_name": "Tetranychus urticae",

        "description": (
            "Two-spotted spider mites are tiny plant-feeding pests "
            "that damage tomato leaves by sucking plant cell contents."
        ),

        "symptoms": [
            "Tiny pale or yellow spots on leaves.",
            "Bronzing or reddish-brown leaf appearance.",
            "Fine webbing on the undersides of leaves.",
            "Leaves may dry and fall during severe infestation."
        ],

        "possible_causes": [
            "Spider mite infestation.",
            "Hot and dry weather.",
            "Nearby weeds and infested plants.",
            "Rapid mite multiplication under favourable conditions."
        ],

        "prevention": [
            "Inspect the undersides of leaves regularly.",
            "Remove heavily infested plant debris.",
            "Control weeds around the crop.",
            "Conserve natural mite predators."
        ],

        "management": [
            "Inspect plants for mites and fine webbing.",
            "Remove severely infested leaves where practical.",
            "Monitor mite populations regularly.",
            "Seek expert guidance if infestation increases."
        ],

        "organic_control": [
            "Conserve beneficial predatory mites.",
            "Maintain field hygiene.",
            "Use locally approved neem-based products according "
            "to their labels."
        ],

        "chemical_control": (
            "For severe infestation, consult an agricultural officer "
            "about a registered miticide suitable for tomato. "
            "Follow label instructions and protect beneficial organisms."
        ),

        "important_note": (
            "Spider mites are pests, not fungal diseases. Confirm "
            "their presence by inspecting the undersides of leaves."
        )
    },


    # ==================================================
    # TOMATO - TARGET SPOT
    # ==================================================

    "Tomato___Target_Spot": {
        "crop": "Tomato",
        "disease": "Target Spot",
        "scientific_name": "Corynespora cassiicola",

        "description": (
            "Target spot is a fungal disease that can affect tomato "
            "leaves, stems and fruits."
        ),

        "symptoms": [
            "Brown circular or irregular leaf lesions.",
            "Concentric rings may develop within lesions.",
            "Yellowing around infected areas.",
            "Leaf drying and premature defoliation."
        ],

        "possible_causes": [
            "Fungal infection from affected crop material.",
            "Warm and humid conditions.",
            "Prolonged leaf wetness.",
            "Poor air circulation."
        ],

        "prevention": [
            "Maintain proper plant spacing.",
            "Avoid prolonged leaf wetness.",
            "Remove infected plant debris.",
            "Practice suitable crop rotation."
        ],

        "management": [
            "Remove affected plant parts where practical.",
            "Improve airflow around plants.",
            "Monitor leaves and fruits regularly.",
            "Seek local agricultural guidance."
        ],

        "organic_control": [
            "Maintain field sanitation.",
            "Remove infected plant debris.",
            "Use locally approved biological products where suitable."
        ],

        "chemical_control": (
            "Consult an agricultural officer for an approved fungicide "
            "suitable for target spot in tomato."
        ),

        "important_note": (
            "Target spot can resemble other leaf spot diseases. "
            "Expert confirmation may be needed."
        )
    },


    # ==================================================
    # TOMATO - YELLOW LEAF CURL VIRUS
    # ==================================================

    "Tomato___Tomato_YellowLeaf_Curl_Virus": {
        "crop": "Tomato",
        "disease": "Tomato Yellow Leaf Curl Virus",
        "scientific_name": "Tomato yellow leaf curl virus complex",

        "description": (
            "Tomato yellow leaf curl is a viral disease transmitted "
            "mainly by whiteflies. It can severely affect plant growth."
        ),

        "symptoms": [
            "Upward or downward curling of leaves.",
            "Yellowing of young leaves.",
            "Shortened stems and internodes.",
            "Stunted plants with a bushy appearance."
        ],

        "possible_causes": [
            "Transmission by infected whiteflies.",
            "Nearby infected tomato plants.",
            "Whitefly host weeds around crop fields.",
            "Infected planting material."
        ],

        "prevention": [
            "Use healthy seedlings.",
            "Protect nursery plants from whiteflies.",
            "Remove alternate weed hosts.",
            "Monitor whitefly populations using suitable traps."
        ],

        "management": [
            "Remove severely infected plants where practical.",
            "Monitor whitefly populations.",
            "Maintain field sanitation.",
            "Seek local agricultural guidance for vector management."
        ],

        "organic_control": [
            "Use suitable insect-exclusion nets in nurseries.",
            "Remove infected plants and weed hosts.",
            "Conserve natural enemies of whiteflies.",
            "Use locally approved botanical products where appropriate."
        ],

        "chemical_control": (
            "There is no curative chemical treatment for infected plants. "
            "Any whitefly-control product must be locally registered "
            "for tomato and used according to its label."
        ),

        "important_note": (
            "This is a viral disease. Controlling the insect vector "
            "can help reduce further spread but cannot cure an infected plant."
        )
    },


    # ==================================================
    # TOMATO - TOMATO MOSAIC VIRUS
    # ==================================================

    "Tomato___Tomato_mosaic_virus": {
        "crop": "Tomato",
        "disease": "Tomato Mosaic Virus",
        "scientific_name": "Tomato mosaic virus",

        "description": (
            "Tomato mosaic virus is a viral disease that affects "
            "tomato plants and can reduce plant growth and crop production."
        ),

        "symptoms": [
            "Light and dark green mottling on leaves.",
            "Distorted or puckered leaflets.",
            "Wilting of young leaves.",
            "Stunted plant growth."
        ],

        "possible_causes": [
            "Infected seeds or planting material.",
            "Spread through contaminated hands, clothing and tools.",
            "Contact with infected plant debris."
        ],

        "prevention": [
            "Use disease-free seeds and healthy seedlings.",
            "Clean and disinfect tools regularly.",
            "Wash hands after handling infected plants.",
            "Remove infected plant debris safely."
        ],

        "management": [
            "Remove and safely dispose of infected plants.",
            "Avoid handling healthy plants after infected plants.",
            "Maintain field sanitation.",
            "Follow crop rotation recommended by local experts."
        ],

        "organic_control": [
            "Maintain good field hygiene.",
            "Remove infected plants promptly.",
            "Clean tools and equipment before reuse."
        ],

        "chemical_control": (
            "There is no curative chemical treatment for an established "
            "plant virus infection. Manage the disease through prevention, "
            "sanitation and removal of infected plants."
        ),

        "important_note": (
            "AI predictions are preliminary. Confirm the disease with "
            "an agricultural expert before taking crop-management decisions."
        )
    },


    # ==================================================
    # TOMATO - HEALTHY
    # ==================================================

    "Tomato___healthy": {
        "crop": "Tomato",
        "disease": "Healthy",
        "scientific_name": "No disease detected by the model",

        "description": (
            "The model classified the uploaded tomato leaf as healthy. "
            "This does not guarantee that the entire plant is disease-free."
        ),

        "symptoms": [
            "No obvious disease symptoms were identified by the model."
        ],

        "possible_causes": [
            "The uploaded leaf appears consistent with the healthy "
            "class learned by the model."
        ],

        "prevention": [
            "Use healthy seeds and seedlings.",
            "Maintain balanced irrigation and nutrition.",
            "Keep the field clean.",
            "Inspect leaves regularly for changes."
        ],

        "management": [
            "Continue routine crop monitoring.",
            "Remove damaged or decaying plant material.",
            "Maintain proper plant spacing and airflow."
        ],

        "organic_control": [
            "Maintain soil health with suitable organic matter.",
            "Use integrated pest management practices.",
            "Conserve beneficial insects."
        ],

        "chemical_control": (
            "No disease-specific chemical treatment is indicated "
            "by this healthy classification."
        ),

        "important_note": (
            "A healthy prediction is not a guarantee. Continue "
            "regular field inspection and consult an expert if symptoms appear."
        )
    }
,

    "Bell_Pepper___Bacterial_spot": {
            "crop": "Bell Pepper",
            "disease": "Bacterial Spot",
            "scientific_name": "Xanthomonas spp.",
            "description": "Bacterial spot is a bacterial disease that can affect pepper leaves, stems and fruits.",
            "symptoms": [
                    "Small dark, water-soaked spots on leaves.",
                    "Spots may develop yellow halos and become dry or irregular.",
                    "Raised or scabby spots may appear on fruits.",
                    "Severe leaf infection can cause premature leaf drop."
            ],
            "possible_causes": [
                    "Infection by pathogenic Xanthomonas bacteria.",
                    "Warm, wet weather and prolonged leaf wetness.",
                    "Spread by rain splash, contaminated tools or infected planting material."
            ],
            "prevention": [
                    "Use healthy, disease-free seeds and seedlings.",
                    "Avoid overhead irrigation where practical.",
                    "Maintain suitable plant spacing and airflow.",
                    "Clean tools and remove infected crop debris."
            ],
            "management": [
                    "Inspect leaves and fruits regularly.",
                    "Remove severely affected plant parts where practical.",
                    "Avoid handling plants when foliage is wet.",
                    "Seek local agricultural advice for confirmation and field management."
            ],
            "organic_control": [
                    "Maintain field sanitation and remove infected debris.",
                    "Use only locally approved biological products labelled for the crop and problem."
            ],
            "chemical_control": "Consult a local agricultural officer about products registered for bacterial spot on pepper. Follow the product label and local safety guidance.",
            "important_note": "Leaf spots can have several causes. An AI prediction does not confirm the pathogen; obtain expert confirmation before treatment."
    },

    "Bell_Pepper___healthy": {
            "crop": "Bell Pepper",
            "disease": "Healthy",
            "scientific_name": "No disease detected by the model",
            "description": "The model classified the uploaded bell pepper leaf as healthy. This does not guarantee that the entire plant is free from disease or pests.",
            "symptoms": [
                    "The leaf appears generally green and intact.",
                    "No clear disease lesions or widespread yellowing may be visible.",
                    "A healthy classification does not rule out early or hidden problems."
            ],
            "possible_causes": [
                    "The uploaded image is most similar to the healthy bell pepper leaf class learned by the model.",
                    "No specific disease or pest is indicated by this healthy prediction."
            ],
            "prevention": [
                    "Use healthy seeds and seedlings.",
                    "Maintain balanced irrigation and nutrition.",
                    "Provide suitable spacing and airflow.",
                    "Inspect both sides of leaves regularly."
            ],
            "management": [
                    "Continue routine crop monitoring.",
                    "Check for new spots, curling, yellowing or pest activity.",
                    "Remove damaged or decaying plant material where practical.",
                    "Seek local advice if symptoms appear."
            ],
            "organic_control": [
                    "Maintain soil health with suitable organic matter.",
                    "Use integrated pest management and conserve beneficial insects.",
                    "Use locally approved products only when a specific problem is identified."
            ],
            "chemical_control": "No disease-specific chemical treatment is indicated by this healthy classification. Do not apply pesticides solely because of an AI result.",
            "important_note": "A healthy prediction is not a guarantee that the plant is disease-free. Inspect the whole plant and seek expert advice if symptoms are present."
    },

    "Paddy___bacterial_leaf_blight": {
            "crop": "Paddy",
            "disease": "Bacterial Leaf Blight",
            "scientific_name": "Xanthomonas oryzae pv. oryzae",
            "description": "Bacterial leaf blight is a rice disease that damages leaf tissue and can reduce crop growth and yield.",
            "symptoms": [
                    "Water-soaked yellowish streaks may begin near leaf tips or margins.",
                    "Lesions can enlarge and turn yellow to straw-coloured.",
                    "Severely affected leaves may dry from the tip downward.",
                    "Seedling infection may cause wilting known as kresek."
            ],
            "possible_causes": [
                    "Infection by Xanthomonas oryzae pv. oryzae.",
                    "Spread through rain, irrigation water, wind-driven rain or infected plant material.",
                    "Warm, humid conditions and susceptible crop varieties."
            ],
            "prevention": [
                    "Use healthy seed and suitable resistant or tolerant varieties where available.",
                    "Maintain field sanitation and remove infected residues appropriately.",
                    "Avoid excessive nitrogen application.",
                    "Use balanced fertilizer and proper water management."
            ],
            "management": [
                    "Inspect fields regularly, especially after storms.",
                    "Manage nitrogen and irrigation according to local recommendations.",
                    "Remove volunteer rice and grassy hosts where advised.",
                    "Contact an agricultural extension officer for diagnosis and local management."
            ],
            "organic_control": [
                    "Maintain field hygiene and balanced crop nutrition.",
                    "Use locally approved biological products only where efficacy and crop registration are established."
            ],
            "chemical_control": "Chemical control is not a substitute for resistant varieties and good field practices. Consult local agricultural authorities for any registered product and follow its label.",
            "important_note": "Bacterial leaf blight can resemble other leaf disorders. Confirm the cause before choosing a treatment."
    },

    "Paddy___bacterial_leaf_streak": {
            "crop": "Paddy",
            "disease": "Bacterial Leaf Streak",
            "scientific_name": "Xanthomonas oryzae pv. oryzicola",
            "description": "Bacterial leaf streak is a rice disease that causes narrow, water-soaked streaks between leaf veins.",
            "symptoms": [
                    "Fine, translucent or water-soaked streaks between leaf veins.",
                    "Streaks may turn yellowish or brown as they age.",
                    "Bacterial ooze may be visible under humid conditions.",
                    "Affected leaves can dry when infection is severe."
            ],
            "possible_causes": [
                    "Infection by Xanthomonas oryzae pv. oryzicola.",
                    "Spread by wind-driven rain, water and infected plant material.",
                    "Warm, humid weather and dense crop growth."
            ],
            "prevention": [
                    "Use healthy seed and locally recommended varieties.",
                    "Maintain field sanitation.",
                    "Avoid excessive nitrogen fertilizer.",
                    "Use suitable spacing and water management."
            ],
            "management": [
                    "Monitor fields for narrow interveinal streaks.",
                    "Remove volunteer rice and grassy hosts where advised.",
                    "Maintain balanced nutrition and avoid unnecessary leaf wetness.",
                    "Seek confirmation from a local agricultural expert."
            ],
            "organic_control": [
                    "Maintain field hygiene and remove infected residues as recommended.",
                    "Use only locally approved biological products with expert guidance."
            ],
            "chemical_control": "Consult local agricultural authorities before using any crop-protection product; use only products registered for rice and this problem.",
            "important_note": "Symptoms can be confused with other bacterial or fungal diseases. AI output alone cannot confirm bacterial infection."
    },

    "Paddy___bacterial_panicle_blight": {
            "crop": "Paddy",
            "disease": "Bacterial Panicle Blight",
            "scientific_name": "Burkholderia glumae (commonly associated)",
            "description": "Bacterial panicle blight affects rice panicles and developing grains, particularly around heading and grain filling.",
            "symptoms": [
                    "Panicle branches or spikelets may become discoloured.",
                    "Unfilled or partially filled grains may occur.",
                    "Individual grains may show brown or grey discoloration.",
                    "Affected panicles may have poor grain filling."
            ],
            "possible_causes": [
                    "Bacterial infection, commonly associated with Burkholderia glumae.",
                    "Warm and humid conditions around flowering.",
                    "Infected seed and contaminated plant material may contribute to spread."
            ],
            "prevention": [
                    "Use certified or tested healthy seed.",
                    "Choose locally recommended varieties and planting dates.",
                    "Avoid excessive nitrogen and maintain balanced crop nutrition.",
                    "Maintain field sanitation."
            ],
            "management": [
                    "Inspect panicles around heading and grain filling.",
                    "Use healthy seed for the next crop.",
                    "Manage crop nutrition and irrigation according to local recommendations.",
                    "Seek laboratory or agricultural expert confirmation."
            ],
            "organic_control": [
                    "Use clean seed and maintain field hygiene.",
                    "Use only locally approved biological approaches supported by agricultural experts."
            ],
            "chemical_control": "There may be no reliably curative field treatment once panicles are infected. Ask a local agricultural officer about locally approved preventive options; follow all labels.",
            "important_note": "Panicle discoloration and poor grain filling have several possible causes. Confirm the disease before making management decisions."
    },

    "Paddy___black_stem_borer": {
            "crop": "Paddy",
            "disease": "Black Stem Borer",
            "scientific_name": "Stem-boring insect; exact species should be locally confirmed",
            "description": "The model's black stem borer class represents suspected stem-borer damage in rice. Stem-boring insects feed inside tillers and can reduce productive panicles.",
            "symptoms": [
                    "Affected central shoots may dry and pull out easily.",
                    "Dead-heart symptoms may occur during vegetative growth.",
                    "White or empty panicles may occur at later growth stages.",
                    "Bore holes, frass or larvae may be found inside damaged tillers."
            ],
            "possible_causes": [
                    "Larvae of a rice stem-boring insect feeding inside stems.",
                    "Infested stubble or crop residues can carry insect stages.",
                    "Adult moth activity and egg laying in the crop."
            ],
            "prevention": [
                    "Monitor fields and inspect damaged tillers regularly.",
                    "Manage crop residues and stubble according to local recommendations.",
                    "Use locally recommended planting practices and varieties.",
                    "Conserve natural enemies and avoid unnecessary broad-spectrum spraying."
            ],
            "management": [
                    "Open a few damaged tillers to check for larvae and feeding tunnels.",
                    "Remove and destroy infested plant parts where practical and locally advised.",
                    "Monitor adult activity and crop stage.",
                    "Obtain species identification and local advice before treatment."
            ],
            "organic_control": [
                    "Conserve parasitoids and predators.",
                    "Use mechanical removal or locally approved biological controls where appropriate."
            ],
            "chemical_control": "Do not select an insecticide from the AI label alone. Confirm the pest species and consult local agricultural authorities for a registered rice product and correct timing.",
            "important_note": "The model class name does not establish the exact insect species. Confirm the pest in the field before treatment."
    },

    "Paddy___blast": {
            "crop": "Paddy",
            "disease": "Blast",
            "scientific_name": "Magnaporthe oryzae (syn. Pyricularia oryzae)",
            "description": "Rice blast is a fungal disease that can affect leaves, nodes and panicles and may cause significant yield loss.",
            "symptoms": [
                    "Spindle-shaped leaf lesions with grey or whitish centres and darker margins.",
                    "Lesions may enlarge and merge under favourable conditions.",
                    "Node infection can cause darkened, weakened nodes.",
                    "Neck or panicle infection can cause poorly filled or empty grains."
            ],
            "possible_causes": [
                    "Infection by the rice blast fungus.",
                    "High humidity, leaf wetness and suitable temperatures.",
                    "Excessive nitrogen and susceptible varieties can increase risk."
            ],
            "prevention": [
                    "Grow locally recommended resistant or tolerant varieties where available.",
                    "Use balanced fertilizer and avoid excessive nitrogen.",
                    "Maintain suitable planting density and field sanitation.",
                    "Monitor crops during humid weather and at heading."
            ],
            "management": [
                    "Inspect leaves, nodes and panicles regularly.",
                    "Manage fertilizer and water according to local recommendations.",
                    "Remove volunteer rice and infected residues where advised.",
                    "Seek timely advice from an agricultural extension officer."
            ],
            "organic_control": [
                    "Maintain field sanitation and balanced crop nutrition.",
                    "Use locally approved biological products only where recommended for rice blast."
            ],
            "chemical_control": "If needed, consult local agricultural authorities for a fungicide registered for rice blast and the crop stage. Follow label directions and resistance-management advice.",
            "important_note": "Blast symptoms can resemble other leaf spots. Confirm the disease and local risk before applying fungicides."
    },

    "Paddy___brown_spot": {
            "crop": "Paddy",
            "disease": "Brown Spot",
            "scientific_name": "Bipolaris oryzae",
            "description": "Brown spot is a fungal disease of rice that commonly affects leaves and can also affect grains and seedlings.",
            "symptoms": [
                    "Small circular or oval brown spots on leaves.",
                    "Spots may develop grey or pale centres with dark margins.",
                    "Severely affected leaves may yellow and dry.",
                    "Grain discoloration or seedling damage may occur."
            ],
            "possible_causes": [
                    "Infection by Bipolaris oryzae.",
                    "Infected seed and crop residues can carry the fungus.",
                    "Nutrient-stressed plants and humid conditions may increase disease impact."
            ],
            "prevention": [
                    "Use healthy, treated seed where recommended.",
                    "Maintain balanced soil fertility, especially adequate potassium.",
                    "Remove or manage infected crop residues.",
                    "Use locally recommended varieties and crop practices."
            ],
            "management": [
                    "Inspect leaves and grains for characteristic spots.",
                    "Correct nutrient deficiencies based on soil advice.",
                    "Manage crop residues and weeds appropriately.",
                    "Seek local agricultural guidance for severe outbreaks."
            ],
            "organic_control": [
                    "Maintain soil health and balanced nutrition.",
                    "Use only locally approved biological seed or crop treatments with expert guidance."
            ],
            "chemical_control": "Consult an agricultural officer for a registered rice brown spot treatment, if necessary. Follow product labels and local recommendations.",
            "important_note": "Brown spots can result from several diseases or nutrient problems. Confirm the cause before treatment."
    },

    "Paddy___downy_mildew": {
            "crop": "Paddy",
            "disease": "Downy Mildew",
            "scientific_name": "Sclerophthora macrospora (rice downy mildew pathogen)",
            "description": "Rice downy mildew is a disease that can cause abnormal leaf growth and distortion, especially in young plants.",
            "symptoms": [
                    "Pale yellow or whitish streaks may appear on leaves.",
                    "Leaves may become narrow, twisted or malformed.",
                    "Affected plants may be stunted.",
                    "White downy growth may be visible under humid conditions in some cases."
            ],
            "possible_causes": [
                    "Infection by a downy mildew pathogen.",
                    "High moisture and wet field conditions can favour disease development.",
                    "Infected plant material and suitable host conditions may contribute."
            ],
            "prevention": [
                    "Use healthy seed and locally recommended varieties.",
                    "Maintain field drainage and avoid prolonged stagnant conditions where practical.",
                    "Remove severely affected plants where advised.",
                    "Keep fields and irrigation channels managed."
            ],
            "management": [
                    "Inspect young plants for unusual leaf distortion and streaking.",
                    "Improve drainage where appropriate.",
                    "Remove affected plants as recommended by local experts.",
                    "Seek confirmation because similar symptoms can have other causes."
            ],
            "organic_control": [
                    "Maintain field sanitation and appropriate water management.",
                    "Use only locally approved biological options under expert guidance."
            ],
            "chemical_control": "Consult local agricultural authorities for accurate diagnosis and any registered management option. Do not apply fungicides solely from an AI prediction.",
            "important_note": "Rice downy mildew is not the same as grape downy mildew. Confirm the rice disease locally before treatment."
    },

    "Paddy___hispa": {
            "crop": "Paddy",
            "disease": "Rice Hispa",
            "scientific_name": "Dicladispa armigera",
            "description": "Rice hispa is a leaf-feeding beetle pest. Adults scrape leaf surfaces and larvae mine within leaves.",
            "symptoms": [
                    "White, parallel feeding streaks or scraped patches on leaves.",
                    "Leaves may look papery or whitish.",
                    "Leaf tips and margins may dry when damage is severe.",
                    "Adult beetles or larvae may be found on affected plants."
            ],
            "possible_causes": [
                    "Infestation by rice hispa beetles.",
                    "Adults feeding on leaf surfaces and larvae mining inside leaves.",
                    "Weedy grasses and nearby infested fields may support pest populations."
            ],
            "prevention": [
                    "Monitor fields, especially young crops, for beetles and leaf scraping.",
                    "Manage weeds and grassy hosts around fields.",
                    "Avoid excessive nitrogen that encourages lush growth.",
                    "Conserve natural enemies."
            ],
            "management": [
                    "Inspect leaves and confirm the presence of beetles or mines.",
                    "Remove heavily infested leaves where practical in small plots.",
                    "Coordinate monitoring with neighbouring fields where possible.",
                    "Seek local pest-management advice if damage increases."
            ],
            "organic_control": [
                    "Hand-pick beetles in small plots where practical.",
                    "Conserve predators and parasitoids.",
                    "Use only locally approved biological or botanical products according to label directions."
            ],
            "chemical_control": "Use insecticides only after confirming the pest and economic need. Consult local agricultural authorities for a registered rice hispa product and follow its label.",
            "important_note": "Leaf scraping can be caused by other pests or physical damage. Confirm rice hispa before treatment."
    },

    "Paddy___leaf_roller": {
            "crop": "Paddy",
            "disease": "Rice Leaf Folder (Leaf Roller)",
            "scientific_name": "Cnaphalocrocis medinalis",
            "description": "The rice leaf folder is a caterpillar pest that folds or rolls leaves and feeds on the green tissue inside.",
            "symptoms": [
                    "Leaves are folded or rolled lengthwise and held with silken threads.",
                    "White, transparent feeding streaks appear inside folded leaves.",
                    "Leaves may dry and look scorched when damage is heavy.",
                    "Green caterpillars or frass may be present inside folded leaves."
            ],
            "possible_causes": [
                    "Larvae of the rice leaf folder moth feeding within folded leaves.",
                    "Dense crop growth and favourable weather can support pest populations.",
                    "Adult moths lay eggs on rice foliage."
            ],
            "prevention": [
                    "Monitor fields for folded leaves and larvae.",
                    "Avoid excessive nitrogen fertilizer.",
                    "Maintain field and bund weed management as locally recommended.",
                    "Conserve spiders and other natural enemies."
            ],
            "management": [
                    "Open folded leaves to check for larvae and feeding damage.",
                    "Monitor the proportion of affected leaves and crop growth stage.",
                    "Avoid unnecessary insecticide use when natural enemies are active.",
                    "Seek local advice if infestation reaches recommended action levels."
            ],
            "organic_control": [
                    "Conserve spiders, parasitoids and other beneficial organisms.",
                    "Use locally approved biological controls, such as suitable microbial products, only according to label and expert advice."
            ],
            "chemical_control": "If treatment is justified, consult local agricultural authorities for a registered product and correct timing. Follow label instructions and protect beneficial insects.",
            "important_note": "The AI class is a suspected leaf-folder identification. Verify folded leaves and larvae in the field."
    },

    "Paddy___normal": {
            "crop": "Paddy",
            "disease": "Normal (Healthy)",
            "scientific_name": "No disease detected by the model",
            "description": "The model classified the uploaded paddy image as normal. This does not guarantee that the entire crop is free from disease, pests or nutrient problems.",
            "symptoms": [
                    "The photographed plant appears generally consistent with the model's normal class.",
                    "No clear target symptoms may be visible in the submitted image.",
                    "Early or hidden problems may not be detectable from one image."
            ],
            "possible_causes": [
                    "The uploaded image is most similar to the normal paddy class learned by the model.",
                    "The model has not identified a specific disease or pest in this image."
            ],
            "prevention": [
                    "Use healthy seed and locally recommended varieties.",
                    "Maintain balanced irrigation and fertilizer management.",
                    "Monitor fields regularly for pests, diseases and nutrient stress.",
                    "Maintain field sanitation."
            ],
            "management": [
                    "Continue routine field scouting throughout the season.",
                    "Inspect leaves, stems, roots and panicles as the crop develops.",
                    "Check water and nutrient management.",
                    "Seek expert advice if symptoms appear."
            ],
            "organic_control": [
                    "Maintain soil health and biodiversity.",
                    "Use integrated pest management and conserve beneficial organisms.",
                    "Use locally approved inputs only when a specific problem is identified."
            ],
            "chemical_control": "No disease-specific chemical treatment is indicated by this normal classification. Do not apply pesticides solely because of an AI result.",
            "important_note": "A normal prediction does not guarantee a disease-free field. Continue regular crop inspection."
    },

    "Paddy___tungro": {
            "crop": "Paddy",
            "disease": "Rice Tungro",
            "scientific_name": "Rice tungro bacilliform virus and Rice tungro spherical virus",
            "description": "Rice tungro is a viral disease complex that can stunt rice plants and reduce tillering and grain production.",
            "symptoms": [
                    "Leaves may turn yellow to orange-yellow.",
                    "Plants may be stunted with reduced tillering.",
                    "Leaves may become short or narrow.",
                    "Flowering and grain filling may be delayed or reduced."
            ],
            "possible_causes": [
                    "Infection by rice tungro viruses.",
                    "Spread mainly by green leafhoppers, especially Nephotettix species.",
                    "Infected volunteer rice and nearby sources can help maintain the viruses and vectors."
            ],
            "prevention": [
                    "Use locally recommended tungro-tolerant varieties where available.",
                    "Synchronize planting and follow local crop calendars where advised.",
                    "Remove volunteer rice and grassy hosts as recommended.",
                    "Monitor green leafhopper populations."
            ],
            "management": [
                    "Inspect fields for yellowing and stunting and confirm with an expert.",
                    "Remove severely affected plants where locally recommended.",
                    "Manage green leafhopper populations using integrated pest management.",
                    "Coordinate crop sanitation and planting practices with local extension advice."
            ],
            "organic_control": [
                    "Conserve natural enemies of green leafhoppers.",
                    "Use field sanitation and locally recommended cultural practices.",
                    "Use only approved botanical or biological products where appropriate."
            ],
            "chemical_control": "There is no chemical cure for a plant already infected by tungro viruses. Any vector-control product must be registered for rice and used only on local expert advice.",
            "important_note": "Tungro is viral; insect control may reduce spread but does not cure infected plants. Confirm the diagnosis before action."
    },

    "Paddy___yellow_stem_borer": {
            "crop": "Paddy",
            "disease": "Yellow Stem Borer",
            "scientific_name": "Scirpophaga incertulas",
            "description": "Yellow stem borer is an important rice insect pest. Its larvae bore into stems and can cause dead hearts and whiteheads.",
            "symptoms": [
                    "Dead hearts: central shoots dry and can be pulled out easily.",
                    "Whiteheads: panicles become whitish and may contain empty grains.",
                    "Small bore holes or frass may be visible on stems.",
                    "Larvae may be found inside affected tillers."
            ],
            "possible_causes": [
                    "Larval feeding by Scirpophaga incertulas inside rice stems.",
                    "Egg masses are often laid on rice leaves.",
                    "Infested stubble and crop residues can support carryover."
            ],
            "prevention": [
                    "Scout fields regularly for egg masses and dead hearts.",
                    "Use locally recommended planting schedules and varieties.",
                    "Manage stubble and crop residues as advised.",
                    "Conserve parasitoids and other natural enemies."
            ],
            "management": [
                    "Check damaged tillers by splitting stems and looking for larvae.",
                    "Remove egg masses or infested tillers where practical and locally recommended.",
                    "Monitor pest levels and crop growth stage.",
                    "Seek local agricultural guidance for integrated management."
            ],
            "organic_control": [
                    "Conserve natural enemies and parasitoids.",
                    "Use locally approved biological control options where recommended."
            ],
            "chemical_control": "Use insecticides only when local action thresholds and expert advice justify them. Select only a product registered for rice stem borer and follow its label.",
            "important_note": "Dead hearts and whiteheads may have other causes. Confirm stem-borer presence before treatment."
    },

    "Potato___Early_blight": {
            "crop": "Potato",
            "disease": "Early Blight",
            "scientific_name": "Alternaria solani",
            "description": "Potato early blight is a fungal disease that commonly affects older leaves and may also damage stems and tubers.",
            "symptoms": [
                    "Brown to dark lesions, often with concentric target-like rings, on leaves.",
                    "Yellowing around lesions and drying of older leaves.",
                    "Lesions may enlarge and merge under favourable conditions.",
                    "Dark, sunken lesions may sometimes occur on tubers."
            ],
            "possible_causes": [
                    "Infection by Alternaria solani.",
                    "Infected crop debris and volunteer potato plants.",
                    "Warm conditions, leaf wetness and stressed plants can favour disease."
            ],
            "prevention": [
                    "Use healthy certified seed tubers.",
                    "Practice crop rotation with non-host crops.",
                    "Remove volunteer plants and manage crop residues.",
                    "Maintain balanced nutrition and avoid prolonged leaf wetness."
            ],
            "management": [
                    "Inspect lower and older leaves regularly.",
                    "Remove severely affected foliage where practical and safe.",
                    "Maintain adequate irrigation and balanced fertilizer.",
                    "Seek local agricultural advice if symptoms spread."
            ],
            "organic_control": [
                    "Maintain field sanitation and crop rotation.",
                    "Use locally approved biological products only where recommended for potato early blight."
            ],
            "chemical_control": "Consult local agricultural authorities for a fungicide registered for potato early blight. Follow label directions, pre-harvest intervals and resistance-management guidance.",
            "important_note": "Early blight can resemble other leaf diseases and nutrient disorders. Confirm the diagnosis before treatment."
    },

    "Potato___Late_blight": {
            "crop": "Potato",
            "disease": "Late Blight",
            "scientific_name": "Phytophthora infestans",
            "description": "Potato late blight is a destructive disease that can spread rapidly in cool, wet conditions and affect leaves, stems and tubers.",
            "symptoms": [
                    "Water-soaked, pale or dark green lesions on leaves that turn brown or black.",
                    "White growth may appear on the underside of leaf margins in humid weather.",
                    "Dark lesions can develop on stems.",
                    "Tubers may develop firm, brown or reddish-brown rot."
            ],
            "possible_causes": [
                    "Infection by Phytophthora infestans.",
                    "Cool, humid weather and prolonged leaf wetness.",
                    "Infected seed tubers, volunteer plants or nearby infected crops."
            ],
            "prevention": [
                    "Use certified disease-free seed tubers.",
                    "Grow locally recommended varieties with suitable resistance where available.",
                    "Destroy volunteer potatoes and manage infected plant material as advised.",
                    "Monitor crops closely during cool, wet weather."
            ],
            "management": [
                    "Inspect crops frequently during favourable weather.",
                    "Remove and safely manage infected plants according to local guidance.",
                    "Avoid moving contaminated soil or plant material between fields.",
                    "Seek prompt agricultural advice because the disease can spread quickly."
            ],
            "organic_control": [
                    "Maintain field sanitation and remove volunteer potato plants.",
                    "Use only locally approved biological options where supported by local recommendations."
            ],
            "chemical_control": "Consult an agricultural officer promptly about a fungicide registered for potato late blight in your area. Follow label directions, spray intervals, safety precautions and resistance-management guidance.",
            "important_note": "Late blight can spread quickly and may be confused with other disorders. Obtain prompt expert confirmation."
    },

    "Potato___healthy": {
            "crop": "Potato",
            "disease": "Healthy",
            "scientific_name": "No disease detected by the model",
            "description": "The model classified the uploaded potato leaf as healthy. This does not guarantee that the entire plant or tubers are free from disease or pests.",
            "symptoms": [
                    "The photographed leaf appears generally green and intact.",
                    "No clear target disease symptoms may be visible in the submitted image.",
                    "Early or hidden infections may not be detectable from one photograph."
            ],
            "possible_causes": [
                    "The uploaded image is most similar to the healthy potato class learned by the model.",
                    "No specific disease is indicated by this healthy prediction."
            ],
            "prevention": [
                    "Use certified healthy seed tubers.",
                    "Maintain suitable irrigation, drainage and balanced nutrition.",
                    "Inspect leaves and stems regularly.",
                    "Practice crop rotation and field sanitation."
            ],
            "management": [
                    "Continue routine crop monitoring.",
                    "Inspect foliage, stems and tubers as the crop develops.",
                    "Remove damaged or decaying plant material where practical.",
                    "Seek local advice if symptoms appear."
            ],
            "organic_control": [
                    "Maintain soil health and crop rotation.",
                    "Use integrated pest management and conserve beneficial organisms.",
                    "Use locally approved inputs only when a specific problem is identified."
            ],
            "chemical_control": "No disease-specific chemical treatment is indicated by this healthy classification. Do not apply pesticides solely because of an AI result.",
            "important_note": "A healthy prediction is not a guarantee that the whole plant or tubers are disease-free. Continue field inspection."
    },

    "Paddy___white_stem_borer": {
            "crop": "Paddy",
            "disease": "White Stem Borer",
            "scientific_name": "Scirpophaga innotata (commonly called white stem borer)",
            "description": "White stem borer is a rice stem-boring moth whose larvae feed inside tillers and can damage panicle formation.",
            "symptoms": [
                    "Dead-heart symptoms may appear during vegetative growth.",
                    "Whiteheads or empty panicles may occur at later stages.",
                    "Affected tillers may be easily pulled out.",
                    "Larvae, feeding tunnels or frass may be found inside stems."
            ],
            "possible_causes": [
                    "Larval feeding by white stem borer inside rice stems.",
                    "Infested stubble and crop residues can carry the pest between seasons.",
                    "Moth activity and egg laying in the crop."
            ],
            "prevention": [
                    "Monitor fields for egg masses and damaged tillers.",
                    "Manage stubble and crop residues according to local advice.",
                    "Use synchronized planting and locally recommended practices where advised.",
                    "Conserve parasitoids and predators."
            ],
            "management": [
                    "Split damaged tillers to check for larvae and feeding tunnels.",
                    "Remove and destroy infested plant parts where practical and recommended.",
                    "Monitor crop stage and pest incidence.",
                    "Seek local expert advice before choosing control measures."
            ],
            "organic_control": [
                    "Conserve natural enemies and parasitoids.",
                    "Use mechanical or locally approved biological methods where appropriate."
            ],
            "chemical_control": "Confirm the species and need for intervention first. Consult local agricultural authorities for a registered rice stem-borer product and follow its label.",
            "important_note": "Whiteheads and dead hearts can have multiple causes. Confirm the insect species before treatment."
    }
}


def get_disease_info(class_name):
    """Return disease information for a model class."""
    return DISEASE_DATABASE.get(class_name)
