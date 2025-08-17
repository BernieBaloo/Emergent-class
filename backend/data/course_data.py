# New York State PIRP (Point and Insurance Reduction Program) Course Data
# This mirrors the frontend mock data but serves as the authoritative backend source

COURSE_MODULES = [
    {
        "id": 1,
        "title": "Traffic Crash Problems and Statistics",
        "duration": 45,
        "completed": False,
        "timeSpent": 0,
        "required": True,
        "content": {
            "sections": [
                {
                    "title": "Understanding Traffic Crash Statistics",
                    "content": "New York State experiences approximately 300,000 traffic crashes annually, resulting in over 1,000 fatalities and 150,000 injuries. The economic cost of these crashes exceeds $15 billion per year. Understanding these statistics helps drivers recognize the importance of defensive driving techniques and safe driving practices."
                },
                {
                    "title": "Leading Causes of Traffic Crashes in NY",
                    "content": "The primary causes of traffic crashes in New York include: speeding (30% of fatal crashes), distracted driving (25%), impaired driving (20%), following too closely (15%), and failure to yield right-of-way (10%). Weather-related factors contribute to 18% of all crashes, with snow and ice being significant factors during winter months."
                },
                {
                    "title": "High-Risk Areas and Times",
                    "content": "Most crashes occur during rush hours (7-9 AM and 4-7 PM), on Friday evenings, and during holiday weekends. Urban areas like NYC, Buffalo, and Albany have higher crash rates due to traffic density. Rural areas have higher fatality rates due to higher speeds. Intersections account for 40% of all crashes in New York State."
                },
                {
                    "title": "The Cost of Traffic Crashes",
                    "content": "Beyond human tragedy, traffic crashes impose significant costs: medical expenses, property damage, lost productivity, legal fees, and increased insurance premiums. The average crash costs $18,000, while fatal crashes cost over $1.4 million each. These costs affect all drivers through higher insurance rates and taxes."
                }
            ]
        },
        "quiz": {
            "questions": [
                {
                    "id": 1,
                    "question": "Approximately how many traffic crashes occur in New York State annually?",
                    "options": ["150,000", "200,000", "300,000", "450,000"],
                    "correctAnswer": 2,
                    "explanation": "New York State experiences approximately 300,000 traffic crashes annually according to NYS DMV statistics."
                },
                {
                    "id": 2,
                    "question": "What percentage of fatal crashes in NY are caused by speeding?",
                    "options": ["20%", "25%", "30%", "35%"],
                    "correctAnswer": 2,
                    "explanation": "Speeding is the leading cause of fatal crashes in New York, contributing to 30% of all fatal crashes."
                },
                {
                    "id": 3,
                    "question": "What percentage of crashes occur at intersections in New York State?",
                    "options": ["25%", "30%", "35%", "40%"],
                    "correctAnswer": 3,
                    "explanation": "Intersections are high-risk areas, accounting for 40% of all crashes in New York State."
                }
            ]
        }
    },
    {
        "id": 2,
        "title": "Driving While Intoxicated (DWI) and Hazardous Acts",
        "duration": 50,
        "completed": False,
        "timeSpent": 0,
        "required": True,
        "content": {
            "sections": [
                {
                    "title": "New York State DWI Laws",
                    "content": "In New York, it's illegal to drive with a Blood Alcohol Concentration (BAC) of 0.08% or higher (0.04% for commercial drivers, 0.02% for drivers under 21). First offense penalties include license suspension for 6 months, fines up to $1,000, and possible jail time up to 1 year. Penalties increase dramatically for repeat offenses."
                },
                {
                    "title": "Understanding Blood Alcohol Concentration",
                    "content": "BAC is affected by body weight, gender, food consumption, time elapsed, and number of drinks. One standard drink equals 12 oz beer, 5 oz wine, or 1.5 oz spirits. The body metabolizes alcohol at approximately 0.015% BAC per hour. No amount of coffee, cold showers, or fresh air can speed up this process."
                },
                {
                    "title": "Drug Impairment and Prescription Medications",
                    "content": "New York's DWI laws also cover drug impairment, including prescription medications, over-the-counter drugs, and illegal substances. Many common medications can impair driving ability: antihistamines, pain relievers, antidepressants, and sleep aids. Always read medication labels and consult with healthcare providers about driving safety."
                },
                {
                    "title": "Zero Tolerance and Ignition Interlock Programs",
                    "content": "New York has a Zero Tolerance law for drivers under 21 with any detectable alcohol. The state also requires ignition interlock devices for most DWI convictions. These devices prevent vehicle operation if alcohol is detected on the driver's breath. Violations can result in additional penalties and extended requirements."
                }
            ]
        },
        "quiz": {
            "questions": [
                {
                    "id": 1,
                    "question": "What is the legal BAC limit for drivers 21 and over in New York?",
                    "options": ["0.05%", "0.08%", "0.10%", "0.12%"],
                    "correctAnswer": 1,
                    "explanation": "The legal BAC limit for drivers 21 and over in New York State is 0.08%."
                },
                {
                    "id": 2,
                    "question": "How fast does the body metabolize alcohol?",
                    "options": ["0.010% BAC per hour", "0.015% BAC per hour", "0.020% BAC per hour", "0.025% BAC per hour"],
                    "correctAnswer": 1,
                    "explanation": "The human body metabolizes alcohol at approximately 0.015% BAC per hour, and this process cannot be accelerated."
                },
                {
                    "id": 3,
                    "question": "What is the BAC limit for commercial drivers in New York?",
                    "options": ["0.02%", "0.04%", "0.06%", "0.08%"],
                    "correctAnswer": 1,
                    "explanation": "Commercial drivers in New York have a lower BAC limit of 0.04% due to their professional responsibilities."
                }
            ]
        }
    },
    {
        "id": 3,
        "title": "Aggressive Driving and Road Rage",
        "duration": 40,
        "completed": False,
        "timeSpent": 0,
        "required": True,
        "content": {
            "sections": [
                {
                    "title": "Defining Aggressive Driving",
                    "content": "Aggressive driving includes speeding, tailgating, weaving through traffic, running red lights, making unsafe lane changes, and failing to yield right-of-way. In New York, aggressive driving is defined as committing three or more moving violations during a single, continuous period of driving. This behavior significantly increases crash risk."
                },
                {
                    "title": "Road Rage vs. Aggressive Driving",
                    "content": "Road rage is criminal behavior involving assault with a motor vehicle or other dangerous weapon, while aggressive driving is a traffic offense. Road rage incidents often escalate from aggressive driving situations. Warning signs include honking, yelling, making obscene gestures, blocking other vehicles, or getting out of the vehicle to confront other drivers."
                },
                {
                    "title": "Preventing and Managing Aggressive Encounters",
                    "content": "To avoid aggressive driving: plan adequate travel time, stay calm in traffic, don't take other drivers' actions personally, and use proper following distances. If confronted by an aggressive driver: don't make eye contact, don't respond to gestures, move to the right lane, and consider contacting law enforcement if threatened."
                },
                {
                    "title": "The Psychology of Aggressive Driving",
                    "content": "Aggressive driving often stems from stress, time pressure, anonymity behind the wheel, and personal frustrations. Factors that increase aggressive behavior include heavy traffic, running late, hot weather, and personal problems. Understanding these triggers helps drivers manage their emotions and respond appropriately to challenging situations."
                }
            ]
        },
        "quiz": {
            "questions": [
                {
                    "id": 1,
                    "question": "In New York, aggressive driving is defined as committing how many moving violations in a single period?",
                    "options": ["Two or more", "Three or more", "Four or more", "Five or more"],
                    "correctAnswer": 1,
                    "explanation": "New York defines aggressive driving as committing three or more moving violations during a single, continuous period of driving."
                },
                {
                    "id": 2,
                    "question": "What is the difference between aggressive driving and road rage?",
                    "options": [
                        "No difference, they're the same",
                        "Aggressive driving is criminal, road rage is a traffic offense",
                        "Road rage is criminal, aggressive driving is a traffic offense",
                        "Both are always criminal offenses"
                    ],
                    "correctAnswer": 2,
                    "explanation": "Road rage involves criminal behavior and assault, while aggressive driving is classified as a traffic offense."
                }
            ]
        }
    },
    {
        "id": 4,
        "title": "Psychological Factors and Driving Distractions",
        "duration": 45,
        "completed": False,
        "timeSpent": 0,
        "required": True,
        "content": {
            "sections": [
                {
                    "title": "Emotional State and Driving Performance",
                    "content": "Emotions significantly impact driving ability. Anger, sadness, excitement, and stress can impair judgment, slow reaction times, and increase risk-taking behavior. Studies show that emotionally distressed drivers are 10 times more likely to be involved in crashes. Recognizing emotional states and managing them is crucial for safe driving."
                },
                {
                    "title": "New York's Cell Phone and Texting Laws",
                    "content": "New York prohibits all handheld electronic device use while driving, including texting, calling, and internet browsing. Hands-free devices are permitted for drivers 18 and older. Violations result in fines ($50-$450), points (5 points), and license suspension for novice drivers. Emergency calls to 911 are the only exception."
                },
                {
                    "title": "Types of Driving Distractions",
                    "content": "Distractions fall into three categories: Visual (taking eyes off road), Manual (taking hands off wheel), and Cognitive (taking mind off driving). Common distractions include passengers, eating, grooming, navigation systems, and climate controls. Texting is particularly dangerous as it involves all three types of distraction simultaneously."
                },
                {
                    "title": "Fatigue and Drowsy Driving",
                    "content": "Drowsy driving causes over 100,000 crashes annually nationwide. Warning signs include heavy eyelids, frequent yawning, drifting lanes, missing exits, and difficulty remembering recent driving. Risk factors include shift work, sleep disorders, medications, and driving during natural low-energy periods (2-4 AM and 2-4 PM)."
                }
            ]
        },
        "quiz": {
            "questions": [
                {
                    "id": 1,
                    "question": "How many points are assessed for handheld device violations in New York?",
                    "options": ["3 points", "4 points", "5 points", "6 points"],
                    "correctAnswer": 2,
                    "explanation": "Using a handheld electronic device while driving in New York results in 5 points on your license."
                },
                {
                    "id": 2,
                    "question": "Texting while driving is dangerous because it involves which types of distraction?",
                    "options": [
                        "Only visual distraction",
                        "Visual and manual distraction",
                        "Visual, manual, and cognitive distraction",
                        "Only cognitive distraction"
                    ],
                    "correctAnswer": 2,
                    "explanation": "Texting while driving involves all three types of distraction: visual, manual, and cognitive, making it extremely dangerous."
                }
            ]
        }
    },
    {
        "id": 5,
        "title": "Crash Dynamics and Safety Equipment",
        "duration": 35,
        "completed": False,
        "timeSpent": 0,
        "required": True,
        "content": {
            "sections": [
                {
                    "title": "Understanding Crash Forces",
                    "content": "In a crash, vehicles and occupants experience tremendous forces. A 30 mph crash generates forces equivalent to falling from a 3-story building. Newton's First Law explains that objects in motion stay in motion - without seat belts, occupants continue moving at the vehicle's pre-crash speed until they hit something inside the vehicle."
                },
                {
                    "title": "Seat Belt Laws and Effectiveness",
                    "content": "New York requires all occupants to wear seat belts. Front seat occupants must be buckled, and children under 16 must be restrained regardless of seating position. Seat belts reduce death risk by 45% and serious injury risk by 50% for front-seat passengers. Proper seat belt use requires the lap belt across hips and shoulder belt across chest."
                },
                {
                    "title": "Airbag Systems and Safety",
                    "content": "Airbags are supplemental restraint systems designed to work with seat belts, not replace them. They deploy at speeds of 200+ mph and can cause injury if occupants are too close. Proper seating position maintains 10+ inches between chest and steering wheel. Children under 13 should ride in back seats due to airbag deployment forces."
                },
                {
                    "title": "Child Passenger Safety",
                    "content": "New York law requires children under 8 to be in appropriate car seats or booster seats. Rear-facing seats are required until age 2 or until they reach the seat's weight/height limits. Booster seats are used until children are 4'9\" tall or 8 years old. The back seat is safest for children under 13."
                }
            ]
        },
        "quiz": {
            "questions": [
                {
                    "id": 1,
                    "question": "By what percentage do seat belts reduce the risk of death for front-seat passengers?",
                    "options": ["35%", "40%", "45%", "50%"],
                    "correctAnswer": 2,
                    "explanation": "Seat belts reduce the risk of death by 45% for front-seat passengers in passenger cars."
                },
                {
                    "id": 2,
                    "question": "At what age can children ride in the front seat safely?",
                    "options": ["10 years old", "12 years old", "13 years old", "16 years old"],
                    "correctAnswer": 2,
                    "explanation": "Children should ride in the back seat until at least age 13 due to airbag deployment forces."
                }
            ]
        }
    },
    {
        "id": 6,
        "title": "Defensive Driving Techniques",
        "duration": 40,
        "completed": False,
        "timeSpent": 0,
        "required": True,
        "content": {
            "sections": [
                {
                    "title": "The Smith System of Defensive Driving",
                    "content": "The Smith System includes five key principles: 1) Aim high in steering (look 12-15 seconds ahead), 2) Get the big picture (scan constantly), 3) Keep your eyes moving (check mirrors every 5-8 seconds), 4) Leave yourself an out (maintain escape routes), and 5) Make sure they see you (use signals, lights, and positioning)."
                },
                {
                    "title": "Following Distance and Space Management",
                    "content": "Use the 3-second rule in ideal conditions: pick a fixed object ahead, count seconds from when the lead vehicle passes it until you pass it. Increase to 4-6 seconds in adverse conditions. Maintain larger following distances behind motorcycles, large trucks, and vehicles carrying hazardous materials. Never follow in blind spots."
                },
                {
                    "title": "Scanning and Hazard Recognition",
                    "content": "Effective scanning involves systematic observation of the driving environment. Check mirrors every 5-8 seconds, scan intersections before entering, watch for pedestrians and cyclists, and identify potential conflicts early. Develop a 360-degree awareness by regularly checking all directions, not just straight ahead."
                },
                {
                    "title": "Speed Management and Control",
                    "content": "Posted speed limits are maximum speeds for ideal conditions. Adjust speed for weather, traffic, visibility, and road conditions. Use the 'speed that kills' concept - even small speed increases dramatically affect crash severity. In wet conditions, reduce speed by 5-10 mph; in snow/ice, reduce by 15-20 mph or more."
                }
            ]
        },
        "quiz": {
            "questions": [
                {
                    "id": 1,
                    "question": "How often should you check your mirrors while driving?",
                    "options": ["Every 3-5 seconds", "Every 5-8 seconds", "Every 8-10 seconds", "Every 10-12 seconds"],
                    "correctAnswer": 1,
                    "explanation": "You should check your mirrors every 5-8 seconds to maintain awareness of your surroundings."
                },
                {
                    "id": 2,
                    "question": "In adverse weather conditions, following distance should be increased to:",
                    "options": ["3-4 seconds", "4-6 seconds", "6-8 seconds", "8-10 seconds"],
                    "correctAnswer": 1,
                    "explanation": "In adverse weather conditions, increase your following distance to 4-6 seconds to allow for longer stopping distances."
                }
            ]
        }
    },
    {
        "id": 7,
        "title": "Vehicle Emergencies and Sharing the Road",
        "duration": 40,
        "completed": False,
        "timeSpent": 0,
        "required": True,
        "content": {
            "sections": [
                {
                    "title": "Handling Vehicle Emergencies",
                    "content": "Common vehicle emergencies include tire blowouts, brake failure, steering problems, and engine trouble. For tire blowouts: grip steering wheel firmly, don't brake suddenly, gradually slow down, and steer to a safe location. For brake failure: pump brakes, use parking brake gradually, downshift if possible, and use horn to warn others."
                },
                {
                    "title": "Sharing the Road with Large Trucks",
                    "content": "Large trucks have significant blind spots (No-Zones): directly in front, behind, and on both sides. Never linger in these areas. Trucks need more time and distance to stop - a loaded truck needs 40% more distance than cars. When passing, ensure you can see the truck driver in your mirror before changing lanes."
                },
                {
                    "title": "Motorcycle and Bicycle Safety",
                    "content": "Motorcycles are harder to see due to their size. Always check blind spots before changing lanes or turning. Motorcycles can stop more quickly than cars. Give motorcycles full lane width - they need space to maneuver. When following motorcycles, use a 4-second following distance. Be especially cautious at intersections."
                },
                {
                    "title": "Pedestrian and School Bus Safety",
                    "content": "Pedestrians have right-of-way in crosswalks and at intersections. Yield to pedestrians when turning, even on green lights. School bus laws require stopping when red lights flash and stop arm extends - you must stop at least 20 feet away. Never pass a school bus with flashing red lights from either direction on undivided roads."
                }
            ]
        },
        "quiz": {
            "questions": [
                {
                    "id": 1,
                    "question": "When following a motorcycle, what following distance should you maintain?",
                    "options": ["2 seconds", "3 seconds", "4 seconds", "5 seconds"],
                    "correctAnswer": 2,
                    "explanation": "When following a motorcycle, maintain a 4-second following distance as they can stop more quickly than cars."
                },
                {
                    "id": 2,
                    "question": "How far must you stop from a school bus with flashing red lights?",
                    "options": ["10 feet", "15 feet", "20 feet", "25 feet"],
                    "correctAnswer": 2,
                    "explanation": "You must stop at least 20 feet away from a school bus when its red lights are flashing and stop arm is extended."
                }
            ]
        }
    },
    {
        "id": 8,
        "title": "New York Traffic Laws and Regulations",
        "duration": 45,
        "completed": False,
        "timeSpent": 0,
        "required": True,
        "content": {
            "sections": [
                {
                    "title": "Speed Limits and Zones",
                    "content": "New York speed limits: 25 mph in school zones when children are present, 30 mph in business districts, 55 mph on highways unless posted otherwise, and up to 65 mph on certain interstate highways. Speed limits may be reduced for construction zones, and fines are doubled in work zones when workers are present."
                },
                {
                    "title": "Right-of-Way Rules",
                    "content": "At uncontrolled intersections, yield to traffic from the right. When turning left, yield to oncoming traffic and pedestrians. At four-way stops, the first vehicle to stop has right-of-way; if simultaneous, the vehicle on the right goes first. Always yield to emergency vehicles, pedestrians in crosswalks, and school buses."
                },
                {
                    "title": "Traffic Signals and Signs",
                    "content": "Red means stop completely before the stop line or crosswalk. Yellow means prepare to stop if safe to do so. Green means proceed when safe, but yield to pedestrians and vehicles already in the intersection. Right turns on red are permitted after a complete stop unless posted otherwise. Always yield to pedestrians when turning."
                },
                {
                    "title": "Parking and Standing Regulations",
                    "content": "New York prohibits parking within 15 feet of fire hydrants, 20 feet of crosswalks, 30 feet of stop signs or traffic signals, and 50 feet of railroad crossings. Double parking, parking in bike lanes, and blocking driveways are illegal. NYC has additional restrictions including alternate side parking and commercial vehicle regulations."
                }
            ]
        },
        "quiz": {
            "questions": [
                {
                    "id": 1,
                    "question": "What is the speed limit in New York school zones when children are present?",
                    "options": ["20 mph", "25 mph", "30 mph", "35 mph"],
                    "correctAnswer": 1,
                    "explanation": "The speed limit in New York school zones is 25 mph when children are present."
                },
                {
                    "id": 2,
                    "question": "How far from a fire hydrant must you park?",
                    "options": ["10 feet", "15 feet", "20 feet", "25 feet"],
                    "correctAnswer": 1,
                    "explanation": "You must park at least 15 feet away from fire hydrants in New York State."
                }
            ]
        }
    }
]

FINAL_EXAM = {
    "title": "Point and Insurance Reduction Program (PIRP) Final Assessment",
    "duration": 30,
    "passingScore": 80,
    "questions": [
        {
            "id": 1,
            "question": "What is the legal BAC limit for drivers 21 and over in New York State?",
            "options": ["0.05%", "0.08%", "0.10%", "0.12%"],
            "correctAnswer": 1
        },
        {
            "id": 2,
            "question": "How many points can be reduced from your driving record by completing a PIRP course?",
            "options": ["2 points", "3 points", "4 points", "6 points"],
            "correctAnswer": 2
        },
        {
            "id": 3,
            "question": "What percentage insurance discount do you receive for completing a PIRP course?",
            "options": ["5%", "10%", "15%", "20%"],
            "correctAnswer": 1
        },
        {
            "id": 4,
            "question": "In New York, aggressive driving is defined as committing how many moving violations?",
            "options": ["Two or more", "Three or more", "Four or more", "Five or more"],
            "correctAnswer": 1
        },
        {
            "id": 5,
            "question": "How many points are assessed for using a handheld device while driving in NY?",
            "options": ["3 points", "4 points", "5 points", "6 points"],
            "correctAnswer": 2
        },
        {
            "id": 6,
            "question": "What is the speed limit in NYC school zones when children are present?",
            "options": ["20 mph", "25 mph", "30 mph", "35 mph"],
            "correctAnswer": 1
        },
        {
            "id": 7,
            "question": "How often should you check your mirrors while driving?",
            "options": ["Every 3-5 seconds", "Every 5-8 seconds", "Every 8-10 seconds", "Every 10-12 seconds"],
            "correctAnswer": 1
        },
        {
            "id": 8,
            "question": "When following a motorcycle, what following distance should you maintain?",
            "options": ["2 seconds", "3 seconds", "4 seconds", "5 seconds"],
            "correctAnswer": 2
        },
        {
            "id": 9,
            "question": "By what percentage do seat belts reduce the risk of death for front-seat passengers?",
            "options": ["35%", "40%", "45%", "50%"],
            "correctAnswer": 2
        },
        {
            "id": 10,
            "question": "How far must you stop from a school bus with flashing red lights?",
            "options": ["10 feet", "15 feet", "20 feet", "25 feet"],
            "correctAnswer": 2
        },
        {
            "id": 11,
            "question": "What is the minimum following distance in ideal driving conditions?",
            "options": ["1 second", "2 seconds", "3 seconds", "4 seconds"],
            "correctAnswer": 2
        },
        {
            "id": 12,
            "question": "In adverse weather conditions, following distance should be increased to:",
            "options": ["3-4 seconds", "4-6 seconds", "6-8 seconds", "8-10 seconds"],
            "correctAnswer": 1
        },
        {
            "id": 13,
            "question": "How far from a fire hydrant must you park in New York?",
            "options": ["10 feet", "15 feet", "20 feet", "25 feet"],
            "correctAnswer": 1
        },
        {
            "id": 14,
            "question": "At what age can children safely ride in the front seat?",
            "options": ["10 years old", "12 years old", "13 years old", "16 years old"],
            "correctAnswer": 2
        },
        {
            "id": 15,
            "question": "Approximately how many traffic crashes occur in New York State annually?",
            "options": ["150,000", "200,000", "300,000", "450,000"],
            "correctAnswer": 2
        }
    ]
}

COURSE_REQUIREMENTS = {
    "minimumTime": 320,  # 5 hours 20 minutes in minutes
    "totalModules": 8,
    "passingScore": 80,
    "pointReduction": 4,
    "insuranceDiscount": 10,
    "discountDuration": 3,  # years
    "certification": {
        "provider": "NY State Approved PIRP Course",
        "validFor": "Point reduction and insurance discount",
        "requirements": "Complete all modules with minimum time and pass final exam with 80%"
    }
}