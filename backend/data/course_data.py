# New York State PIRP (Point and Insurance Reduction Program) Course Data
# This mirrors the frontend mock data but serves as the authoritative backend source

# New York State IPIRP (Internet Point and Insurance Reduction Program) Course Data
# Updated with proper reading time calculations, video content, and interactive charts
# Total course time: 320+ minutes as required by NYS DMV

COURSE_MODULES = [
    {
        "id": 1,
        "title": "Traffic Crash Problems and Statistics",
        "duration": 65,  # Increased to include video and chart time
        "completed": False,
        "timeSpent": 0,
        "required": True,
        "readingTime": 25,  # Calculated based on word count
        "videoTime": 25,    # Total video content time
        "chartTime": 15,    # Interactive chart review time
        "content": {
            "sections": [
                {
                    "title": "Understanding Traffic Crash Statistics",
                    "content": "New York State experiences approximately 300,000 traffic crashes annually, resulting in over 1,000 fatalities and 150,000 injuries. These staggering numbers represent not just statistics, but real people whose lives have been forever changed by preventable crashes. The economic cost of these crashes exceeds $15 billion per year, including medical expenses, property damage, lost productivity, emergency response costs, and legal proceedings. Understanding these statistics helps drivers recognize the critical importance of defensive driving techniques and safe driving practices. Every crash has multiple contributing factors, and by learning to identify and avoid these risk factors, we can significantly reduce our chances of being involved in a traffic incident. The data shows that most crashes are preventable through proper education, awareness, and application of defensive driving principles.",
                    "wordCount": 142,
                    "readingTimeSeconds": 38
                },
                {
                    "title": "Leading Causes of Traffic Crashes in NY",
                    "content": "The primary causes of traffic crashes in New York include speeding, which contributes to 30% of fatal crashes, making it the single deadliest factor on our roads. Distracted driving accounts for 25% of crashes, with cell phone use and texting being major contributors to this alarming trend. Impaired driving, including both alcohol and drug impairment, causes 20% of crashes, despite decades of education and enforcement efforts. Following too closely, or tailgating, results in 15% of crashes, particularly during rush hour traffic when drivers become impatient and aggressive. Failure to yield right-of-way accounts for 10% of crashes, often occurring at intersections where drivers fail to properly assess traffic conditions. Weather-related factors contribute to 18% of all crashes throughout the year, with snow and ice being significant factors during winter months, particularly affecting areas like Buffalo, Syracuse, and Albany where lake-effect snow creates hazardous driving conditions.",
                    "wordCount": 155,
                    "readingTimeSeconds": 42
                },
                {
                    "title": "High-Risk Areas and Times",
                    "content": "Traffic crash analysis reveals distinct patterns in when and where crashes are most likely to occur. Most crashes happen during rush hours, specifically between 7-9 AM and 4-7 PM, when traffic volume is highest and drivers are often stressed, tired, or running late. Friday evenings show particularly high crash rates as weekend travel begins and drivers may be fatigued from the work week. Holiday weekends, especially Memorial Day, Fourth of July, and Labor Day, consistently show elevated crash statistics due to increased travel volume and celebratory alcohol consumption. Urban areas like New York City, Buffalo, Rochester, Syracuse, and Albany have higher crash rates due to traffic density, complex intersections, pedestrian activity, and frequent stop-and-go conditions. However, rural areas paradoxically have higher fatality rates despite fewer total crashes, primarily due to higher speeds, delayed emergency response times, and often more severe crash dynamics. Intersections account for 40% of all crashes in New York State, making them the most dangerous locations on our roadways.",
                    "wordCount": 168,
                    "readingTimeSeconds": 45
                },
                {
                    "title": "The Cost of Traffic Crashes",
                    "content": "Beyond the immeasurable human tragedy of death and injury, traffic crashes impose enormous economic costs on society. Medical expenses for crash victims can range from thousands of dollars for minor injuries to hundreds of thousands for severe trauma cases requiring long-term care and rehabilitation. Property damage costs include vehicle repairs or replacement, road infrastructure repairs, and damage to buildings, signs, and other structures. Lost productivity affects not only crash victims but also their employers, families, and the broader economy when skilled workers are injured or killed. Emergency response costs include police investigation, fire department response, emergency medical services, hospital emergency room treatment, and traffic management during crash scenes. Legal fees and court costs burden both individuals and the justice system when crashes result in citations, lawsuits, or criminal proceedings. The average crash costs society approximately $18,000, while fatal crashes impose costs exceeding $1.4 million each when all factors are considered. These costs ultimately affect all drivers through higher insurance rates, increased taxes to fund emergency services, and elevated healthcare costs that impact everyone's premiums.",
                    "wordCount": 186,
                    "readingTimeSeconds": 50
                }
            ]
        },
        "videos": [
            {
                "id": "intro-video",
                "title": "Introduction to Defensive Driving",
                "duration": 180,
                "description": "Overview of defensive driving principles and benefits"
            },
            {
                "id": "crash-scene-video", 
                "title": "Understanding Traffic Crash Scenes",
                "duration": 240,
                "description": "Visual analysis of traffic crash scenarios and prevention"
            }
        ],
        "charts": [
            {
                "id": "crash-stats",
                "title": "New York State Traffic Crash Statistics",
                "minViewTime": 45
            },
            {
                "id": "crash-causes",
                "title": "Leading Causes of Fatal Crashes",
                "minViewTime": 40
            }
        ],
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
        "duration": 70,  # Increased for comprehensive coverage
        "completed": False,
        "timeSpent": 0,
        "required": True,
        "readingTime": 30,
        "videoTime": 25,
        "chartTime": 15,
        "content": {
            "sections": [
                {
                    "title": "New York State DWI Laws and Penalties",
                    "content": "In New York State, it is illegal to operate a motor vehicle with a Blood Alcohol Concentration (BAC) of 0.08% or higher for drivers 21 and older. Commercial drivers face a lower threshold of 0.04% due to their professional responsibilities and the potential for causing mass casualties with large vehicles. Drivers under 21 face New York's Zero Tolerance policy with a limit of just 0.02%, recognizing that any alcohol consumption by underage drivers is illegal. First offense DWI penalties are severe and include automatic license suspension for a minimum of six months, fines ranging from $500 to $1,000, possible jail time up to one year, and mandatory participation in the Drinking Driver Program. Penalties increase dramatically for repeat offenses, with second convictions within ten years resulting in felony charges, license revocation for at least one year, fines up to $5,000, and potential prison sentences up to four years. The state also recognizes Aggravated DWI for BAC levels of 0.18% or higher, which carries enhanced penalties including longer license suspensions and higher fines even for first-time offenders.",
                    "wordCount": 180,
                    "readingTimeSeconds": 48
                },
                {
                    "title": "Understanding Blood Alcohol Concentration and Impairment",
                    "content": "Blood Alcohol Concentration represents the percentage of alcohol in a person's bloodstream and is affected by multiple factors including body weight, gender, food consumption, time elapsed since drinking, rate of consumption, and individual metabolism. One standard drink is defined as 12 ounces of beer (5% alcohol), 5 ounces of wine (12% alcohol), or 1.5 ounces of 80-proof spirits (40% alcohol). The human body metabolizes alcohol at a relatively constant rate of approximately 0.015% BAC per hour, and this process cannot be accelerated by coffee, cold showers, fresh air, or any other method commonly believed to help someone sober up faster. Even at BAC levels below the legal limit, alcohol begins impairing critical driving functions including reaction time, judgment, concentration, coordination, and visual perception. At 0.08% BAC, the legal limit, drivers experience significantly impaired muscle coordination, difficulty detecting danger, impaired reasoning and self-control, and reduced ability to concentrate on multiple tasks simultaneously. The only safe approach is to never drive after consuming any amount of alcohol, as impairment begins with the first drink.",
                    "wordCount": 188,
                    "readingTimeSeconds": 51
                },
                {
                    "title": "Drug Impairment and Prescription Medications",
                    "content": "New York's impaired driving laws extend far beyond alcohol to include illegal drugs, prescription medications, and over-the-counter drugs that can affect driving ability. Many common prescription medications can significantly impair driving performance, including antihistamines used for allergies, pain relievers particularly opioids, antidepressants and anxiety medications, sleep aids and sedatives, muscle relaxants, and certain blood pressure medications. Over-the-counter medications like cold and flu remedies, motion sickness medications, and some dietary supplements can also cause drowsiness, dizziness, or blurred vision. The law requires drivers to understand how their medications affect their driving ability and prohibits operating a vehicle while impaired by any substance, regardless of whether it was legally prescribed or purchased. Drivers should always read medication labels carefully, consult with healthcare providers about driving safety when starting new medications, and never combine medications with alcohol. Police officers are trained to recognize signs of drug impairment through Drug Recognition Expert (DRE) protocols, and conviction for drug-impaired driving carries the same serious penalties as alcohol-impaired driving.",
                    "wordCount": 175,
                    "readingTimeSeconds": 47
                },
                {
                    "title": "Ignition Interlock and Zero Tolerance Programs",
                    "content": "New York has implemented comprehensive programs to prevent repeat DWI offenses and protect young drivers. The Zero Tolerance law applies to all drivers under 21 years old and results in immediate license suspension for any detectable amount of alcohol, even levels below 0.02%. This reflects the state's recognition that underage drinking and driving is both illegal and extremely dangerous due to inexperience with both alcohol and driving. The Ignition Interlock Program requires most DWI offenders to install breath-testing devices in their vehicles that prevent operation if alcohol is detected on the driver's breath. These devices must be installed at the offender's expense, require regular calibration and maintenance, and include features to prevent tampering or circumvention. The interlock period varies based on offense history but typically lasts at least six months for first offenses and longer for repeat violations. Violations of interlock requirements, including missed appointments, failed breath tests, or tampering attempts, result in additional penalties and extended interlock periods. The program has proven highly effective at reducing repeat DWI offenses and keeping impaired drivers off the road.",
                    "wordCount": 181,
                    "readingTimeSeconds": 49
                }
            ]
        },
        "videos": [
            {
                "id": "dwi-consequences-video",
                "title": "DWI: Real Consequences", 
                "duration": 300,
                "description": "Documentary-style presentation of DWI impact"
            },
            {
                "id": "bac-demonstration-video",
                "title": "Blood Alcohol Concentration Effects",
                "duration": 200,
                "description": "Visual demonstration of BAC levels and impairment"
            }
        ],
        "charts": [
            {
                "id": "bac-levels",
                "title": "Blood Alcohol Concentration Legal Limits",
                "minViewTime": 35
            }
        ],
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
        "duration": 55,  # Increased for video and comprehensive coverage
        "completed": False,
        "timeSpent": 0,
        "required": True,
        "readingTime": 25,
        "videoTime": 15,
        "chartTime": 15,
        "content": {
            "sections": [
                {
                    "title": "Defining Aggressive Driving Behaviors",
                    "content": "Aggressive driving encompasses a range of dangerous behaviors that put all road users at risk. In New York State, aggressive driving is legally defined as committing three or more moving violations during a single, continuous period of driving, demonstrating a pattern of reckless disregard for traffic laws and safety. Common aggressive behaviors include excessive speeding, particularly speeding 20 mph or more over the posted limit, tailgating or following too closely behind other vehicles, weaving through traffic lanes without proper signaling, running red lights or stop signs, making unsafe lane changes without adequate clearance, and failing to yield right-of-way to pedestrians or other vehicles. These behaviors significantly increase crash risk by reducing reaction time, limiting escape options, and creating unpredictable situations for other drivers. Research shows that aggressive driving contributes to over 50% of all traffic fatalities nationwide, making it one of the most serious threats on our roadways. The combination of speed and aggression is particularly deadly, as higher speeds exponentially increase both the likelihood of crashes and their severity.",
                    "wordCount": 162,
                    "readingTimeSeconds": 44
                },
                {
                    "title": "Road Rage: Criminal vs. Traffic Violations",
                    "content": "While aggressive driving is classified as a series of traffic violations, road rage crosses the line into criminal behavior involving intentional acts of violence or threats using a motor vehicle or other weapon. Road rage incidents often escalate from seemingly minor traffic situations, such as cutting off another driver, failing to signal, or driving slowly in the left lane. Warning signs of escalating road rage include prolonged honking, yelling or making obscene gestures, deliberately blocking other vehicles or preventing lane changes, following or stalking another driver, getting out of the vehicle to confront another driver, throwing objects at other vehicles, or using the vehicle as a weapon to ram or force another vehicle off the road. Road rage incidents can result in serious felony charges including assault, criminal mischief, reckless endangerment, and even attempted murder in severe cases. The consequences extend far beyond traffic penalties and can include substantial prison sentences, permanent criminal records, civil liability for damages, and lifelong impacts on employment and personal relationships.",
                    "wordCount": 170,
                    "readingTimeSeconds": 46
                },
                {
                    "title": "Preventing and Managing Aggressive Encounters",
                    "content": "Prevention is the most effective strategy for avoiding aggressive driving situations. Plan adequate travel time to reduce stress and time pressure, maintain calm emotional control even when other drivers make mistakes, avoid taking other drivers' actions personally since their behavior usually has nothing to do with you, use proper following distances to avoid pressure situations, stay in the right lane unless passing to avoid conflict with faster drivers, and signal early and clearly when changing lanes or turning. When confronted by an aggressive driver, prioritize safety over pride by avoiding eye contact which can be perceived as a challenge, not responding to gestures or attempts to provoke, moving to the right lane and allowing the aggressive driver to pass, maintaining your position if they try to cut you off rather than competing, pulling over safely if being followed or stalked, and contacting law enforcement immediately if you feel threatened. Never engage with aggressive drivers through gestures, honking, or blocking their movement, as these actions often escalate situations and can lead to dangerous confrontations.",
                    "wordCount": 175,
                    "readingTimeSeconds": 47
                },
                {
                    "title": "The Psychology Behind Aggressive Driving",
                    "content": "Understanding the psychological factors that contribute to aggressive driving helps drivers recognize and control their own tendencies while better predicting and avoiding conflicts with others. Stress from work, personal relationships, financial pressures, or health issues can significantly lower a driver's tolerance for frustration and delay. Time pressure from running late, overscheduled lives, or unrealistic expectations about travel time often leads to risky decision-making and aggressive behaviors. The anonymity provided by being enclosed in a vehicle can reduce normal social inhibitions and make drivers feel disconnected from consequences. Personal attribution errors cause drivers to assume malicious intent in others' mistakes while excusing their own errors as unavoidable circumstances. Environmental factors that increase aggressive driving include heavy traffic congestion, hot weather conditions, construction zones with delays, and special events that increase traffic volume. Individual factors such as age (younger drivers show more aggression), gender (males are more likely to engage in aggressive driving), personality traits like competitiveness or impatience, and substance use all influence aggressive driving tendencies. Recognizing these factors allows drivers to take proactive steps to manage their emotional state and avoid becoming aggressive drivers themselves.",
                    "wordCount": 190,
                    "readingTimeSeconds": 51
                }
            ]
        },
        "videos": [
            {
                "id": "road-rage-scenarios-video",
                "title": "Managing Road Rage Situations",
                "duration": 220,
                "description": "Role-playing scenarios for handling aggressive drivers"
            }
        ],
        "charts": [
            {
                "id": "aggressive-driving",
                "title": "Most Common Aggressive Driving Behaviors", 
                "minViewTime": 35
            }
        ],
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
        "duration": 60,
        "completed": False,
        "timeSpent": 0,
        "required": True,
        "readingTime": 30,
        "videoTime": 15,
        "chartTime": 15,
        "content": {
            "sections": [
                {
                    "title": "Emotional State and Driving Performance",
                    "content": "A driver's emotional and psychological state has profound effects on driving ability, reaction time, and decision-making processes. Strong emotions such as anger, sadness, excitement, anxiety, or stress can significantly impair critical driving functions including judgment, attention span, risk assessment, and impulse control. Research demonstrates that emotionally distressed drivers are up to 10 times more likely to be involved in traffic crashes compared to drivers in normal emotional states. Anger narrows focus and increases risk-taking behavior, while sadness can slow reaction times and reduce attention to surroundings. Excessive excitement or euphoria can lead to overconfidence and poor decision-making, while anxiety and stress cause distraction and hesitation in critical situations. Personal crises such as relationship problems, job loss, financial difficulties, health issues, or family emergencies can create persistent emotional distraction that lasts for days or weeks. Recognizing emotional states and their impact on driving ability is the first step in managing them effectively. Strategies for emotional management include taking time to calm down before driving, using relaxation techniques, avoiding driving when extremely upset, and seeking professional help for persistent emotional problems that interfere with daily functioning.",
                    "wordCount": 188,
                    "readingTimeSeconds": 51
                },
                {
                    "title": "New York's Electronic Device and Texting Laws",
                    "content": "New York has some of the strictest electronic device laws in the nation, prohibiting all handheld electronic device use while driving, including texting, calling, email, internet browsing, gaming, and photography. The law applies to all handheld portable electronic devices including cell phones, smartphones, tablets, GPS devices, and gaming systems. Hands-free devices are permitted for drivers 18 and older through Bluetooth, voice activation, or one-touch activation, but devices cannot be held in the hand even when using hands-free features. Drivers under 18 are prohibited from using any electronic devices, including hands-free systems, except for emergency calls to 911. Violations result in escalating penalties: first offense carries a fine of $50-200 and 5 points, second offense within 18 months increases to $50-250 and 5 points, third and subsequent offenses result in $50-450 fines and 5 points. For novice drivers (junior license or learner permit), any electronic device violation results in immediate 120-day license suspension. The only legal exception is emergency calls to 911, police, fire department, or medical emergency services. Even at red lights or in stopped traffic, handheld device use remains illegal and subject to citation.",
                    "wordCount": 195,
                    "readingTimeSeconds": 52
                },
                {
                    "title": "Understanding the Three Types of Driving Distractions",
                    "content": "Driving distractions are categorized into three distinct types that can occur individually or simultaneously, with combinations being particularly dangerous. Visual distractions take the driver's eyes off the road and include looking at passengers, checking mirrors excessively, reading billboards or signs, looking at crash scenes or roadside activities, using navigation systems, and adjusting radio or climate controls. Manual distractions require taking hands off the steering wheel, such as eating or drinking, grooming activities like applying makeup or shaving, reaching for objects in the vehicle, adjusting seats or mirrors while driving, and handling pets or cargo. Cognitive distractions occur when the mind is not focused on driving tasks, including engaging in intense conversations, daydreaming or being lost in thought, thinking about personal problems or work issues, being under the influence of substances, and experiencing strong emotions. Texting while driving is particularly deadly because it involves all three types of distraction simultaneously: visual (looking at the screen), manual (typing or holding the device), and cognitive (composing and reading messages). Research shows that texting increases crash risk by 23 times compared to focused driving, making it one of the most dangerous activities possible behind the wheel.",
                    "wordCount": 195,
                    "readingTimeSeconds": 52
                },
                {
                    "title": "Fatigue and Drowsy Driving Recognition",
                    "content": "Drowsy driving is a serious safety hazard that causes over 100,000 crashes, 71,000 injuries, and 1,550 deaths annually nationwide, with many more incidents going unreported because drowsiness is difficult to measure after crashes occur. Warning signs of drowsy driving include heavy eyelids or frequent blinking, frequent yawning or rubbing eyes, difficulty maintaining lane position or drifting, missing exits, traffic signs, or turns, difficulty remembering the last few miles driven, frequent head nodding or microsleep episodes lasting 1-4 seconds, and feeling restless, irritable, or aggressive. High-risk factors for drowsy driving include shift workers, especially those working nights or rotating schedules, drivers with untreated sleep disorders like sleep apnea, drivers taking medications that cause drowsiness, young drivers aged 16-24 who often have irregular sleep patterns, commercial drivers operating on tight schedules, and anyone who has slept less than 6 hours in the previous 24 hours. Natural circadian rhythm low points occur between 2-4 AM and 2-4 PM, making these times particularly dangerous for drowsy driving. The only effective countermeasure for drowsiness is sleep - caffeine and other stimulants provide only temporary alertness and can mask dangerous fatigue levels.",
                    "wordCount": 200,
                    "readingTimeSeconds": 54
                }
            ]
        },
        "videos": [
            {
                "id": "distraction-effects-video",
                "title": "The Impact of Distracted Driving",
                "duration": 260,
                "description": "Demonstration of reaction time with various distractions"
            }
        ],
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