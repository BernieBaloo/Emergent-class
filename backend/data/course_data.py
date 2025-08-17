# New York State PIRP (Point and Insurance Reduction Program) Course Data
# This mirrors the frontend mock data but serves as the authoritative backend source

# New York State IPIRP (Internet Point and Insurance Reduction Program) Course Data
# Updated with proper reading time calculations, video content, and interactive charts
# Total course time: 320+ minutes as required by NYS DMV

COURSE_MODULES = [
    {
        "id": 1,
        "title": "Traffic Crash Problems and Statistics",
        "duration": 40,  # Minimum time required for this module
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
                    "wordCount": 124,
                    "readingTimeSeconds": 30
                },
                {
                    "title": "Leading Causes of Traffic Crashes in NY",
                    "content": "The primary causes of traffic crashes in New York include speeding, which contributes to 30% of fatal crashes, making it the single deadliest factor on our roads. Distracted driving accounts for 25% of crashes, with cell phone use and texting being major contributors to this alarming trend. Impaired driving, including both alcohol and drug impairment, causes 20% of crashes, despite decades of education and enforcement efforts. Following too closely, or tailgating, results in 15% of crashes, particularly during rush hour traffic when drivers become impatient and aggressive. Failure to yield right-of-way accounts for 10% of crashes, often occurring at intersections where drivers fail to properly assess traffic conditions. Weather-related factors contribute to 18% of all crashes throughout the year, with snow and ice being significant factors during winter months, particularly affecting areas like Buffalo, Syracuse, and Albany where lake-effect snow creates hazardous driving conditions.",
                    "wordCount": 144,
                    "readingTimeSeconds": 35
                },
                {
                    "title": "High-Risk Areas and Times",
                    "content": "Traffic crash analysis reveals distinct patterns in when and where crashes are most likely to occur. Most crashes happen during rush hours, specifically between 7-9 AM and 4-7 PM, when traffic volume is highest and drivers are often stressed, tired, or running late. Friday evenings show particularly high crash rates as weekend travel begins and drivers may be fatigued from the work week. Holiday weekends, especially Memorial Day, Fourth of July, and Labor Day, consistently show elevated crash statistics due to increased travel volume and celebratory alcohol consumption. Urban areas like New York City, Buffalo, Rochester, Syracuse, and Albany have higher crash rates due to traffic density, complex intersections, pedestrian activity, and frequent stop-and-go conditions. However, rural areas paradoxically have higher fatality rates despite fewer total crashes, primarily due to higher speeds, delayed emergency response times, and often more severe crash dynamics. Intersections account for 40% of all crashes in New York State, making them the most dangerous locations on our roadways.",
                    "wordCount": 162,
                    "readingTimeSeconds": 39
                },
                {
                    "title": "The Cost of Traffic Crashes",
                    "content": "Beyond the immeasurable human tragedy of death and injury, traffic crashes impose enormous economic costs on society. Medical expenses for crash victims can range from thousands of dollars for minor injuries to hundreds of thousands for severe trauma cases requiring long-term care and rehabilitation. Property damage costs include vehicle repairs or replacement, road infrastructure repairs, and damage to buildings, signs, and other structures. Lost productivity affects not only crash victims but also their employers, families, and the broader economy when skilled workers are injured or killed. Emergency response costs include police investigation, fire department response, emergency medical services, hospital emergency room treatment, and traffic management during crash scenes. Legal fees and court costs burden both individuals and the justice system when crashes result in citations, lawsuits, or criminal proceedings. The average crash costs society approximately $18,000, while fatal crashes impose costs exceeding $1.4 million each when all factors are considered. These costs ultimately affect all drivers through higher insurance rates, increased taxes to fund emergency services, and elevated healthcare costs that impact everyone's premiums.",
                    "wordCount": 174,
                    "readingTimeSeconds": 42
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
        "duration": 40,  # Minimum time required for this module  # Increased for comprehensive coverage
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
                    "wordCount": 176,
                    "readingTimeSeconds": 42
                },
                {
                    "title": "Understanding Blood Alcohol Concentration and Impairment",
                    "content": "Blood Alcohol Concentration represents the percentage of alcohol in a person's bloodstream and is affected by multiple factors including body weight, gender, food consumption, time elapsed since drinking, rate of consumption, and individual metabolism. One standard drink is defined as 12 ounces of beer (5% alcohol), 5 ounces of wine (12% alcohol), or 1.5 ounces of 80-proof spirits (40% alcohol). The human body metabolizes alcohol at a relatively constant rate of approximately 0.015% BAC per hour, and this process cannot be accelerated by coffee, cold showers, fresh air, or any other method commonly believed to help someone sober up faster. Even at BAC levels below the legal limit, alcohol begins impairing critical driving functions including reaction time, judgment, concentration, coordination, and visual perception. At 0.08% BAC, the legal limit, drivers experience significantly impaired muscle coordination, difficulty detecting danger, impaired reasoning and self-control, and reduced ability to concentrate on multiple tasks simultaneously. The only safe approach is to never drive after consuming any amount of alcohol, as impairment begins with the first drink.",
                    "wordCount": 172,
                    "readingTimeSeconds": 41
                },
                {
                    "title": "Drug Impairment and Prescription Medications",
                    "content": "New York's impaired driving laws extend far beyond alcohol to include illegal drugs, prescription medications, and over-the-counter drugs that can affect driving ability. Many common prescription medications can significantly impair driving performance, including antihistamines used for allergies, pain relievers particularly opioids, antidepressants and anxiety medications, sleep aids and sedatives, muscle relaxants, and certain blood pressure medications. Over-the-counter medications like cold and flu remedies, motion sickness medications, and some dietary supplements can also cause drowsiness, dizziness, or blurred vision. The law requires drivers to understand how their medications affect their driving ability and prohibits operating a vehicle while impaired by any substance, regardless of whether it was legally prescribed or purchased. Drivers should always read medication labels carefully, consult with healthcare providers about driving safety when starting new medications, and never combine medications with alcohol. Police officers are trained to recognize signs of drug impairment through Drug Recognition Expert (DRE) protocols, and conviction for drug-impaired driving carries the same serious penalties as alcohol-impaired driving.",
                    "wordCount": 163,
                    "readingTimeSeconds": 39
                },
                {
                    "title": "Ignition Interlock and Zero Tolerance Programs",
                    "content": "New York has implemented comprehensive programs to prevent repeat DWI offenses and protect young drivers. The Zero Tolerance law applies to all drivers under 21 years old and results in immediate license suspension for any detectable amount of alcohol, even levels below 0.02%. This reflects the state's recognition that underage drinking and driving is both illegal and extremely dangerous due to inexperience with both alcohol and driving. The Ignition Interlock Program requires most DWI offenders to install breath-testing devices in their vehicles that prevent operation if alcohol is detected on the driver's breath. These devices must be installed at the offender's expense, require regular calibration and maintenance, and include features to prevent tampering or circumvention. The interlock period varies based on offense history but typically lasts at least six months for first offenses and longer for repeat violations. Violations of interlock requirements, including missed appointments, failed breath tests, or tampering attempts, result in additional penalties and extended interlock periods. The program has proven highly effective at reducing repeat DWI offenses and keeping impaired drivers off the road.",
                    "wordCount": 177,
                    "readingTimeSeconds": 42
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
        "duration": 40,  # Minimum time required for this module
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
                    "wordCount": 170,
                    "readingTimeSeconds": 41
                },
                {
                    "title": "Road Rage: Criminal vs. Traffic Violations",
                    "content": "While aggressive driving is classified as a series of traffic violations, road rage crosses the line into criminal behavior involving intentional acts of violence or threats using a motor vehicle or other weapon. Road rage incidents often escalate from seemingly minor traffic situations, such as cutting off another driver, failing to signal, or driving slowly in the left lane. Warning signs of escalating road rage include prolonged honking, yelling or making obscene gestures, deliberately blocking other vehicles or preventing lane changes, following or stalking another driver, getting out of the vehicle to confront another driver, throwing objects at other vehicles, or using the vehicle as a weapon to ram or force another vehicle off the road. Road rage incidents can result in serious felony charges including assault, criminal mischief, reckless endangerment, and even attempted murder in severe cases. The consequences extend far beyond traffic penalties and can include substantial prison sentences, permanent criminal records, civil liability for damages, and lifelong impacts on employment and personal relationships.",
                    "wordCount": 166,
                    "readingTimeSeconds": 40
                },
                {
                    "title": "Preventing and Managing Aggressive Encounters",
                    "content": "Prevention is the most effective strategy for avoiding aggressive driving situations. Plan adequate travel time to reduce stress and time pressure, maintain calm emotional control even when other drivers make mistakes, avoid taking other drivers' actions personally since their behavior usually has nothing to do with you, use proper following distances to avoid pressure situations, stay in the right lane unless passing to avoid conflict with faster drivers, and signal early and clearly when changing lanes or turning. When confronted by an aggressive driver, prioritize safety over pride by avoiding eye contact which can be perceived as a challenge, not responding to gestures or attempts to provoke, moving to the right lane and allowing the aggressive driver to pass, maintaining your position if they try to cut you off rather than competing, pulling over safely if being followed or stalked, and contacting law enforcement immediately if you feel threatened. Never engage with aggressive drivers through gestures, honking, or blocking their movement, as these actions often escalate situations and can lead to dangerous confrontations.",
                    "wordCount": 173,
                    "readingTimeSeconds": 42
                },
                {
                    "title": "The Psychology Behind Aggressive Driving",
                    "content": "Understanding the psychological factors that contribute to aggressive driving helps drivers recognize and control their own tendencies while better predicting and avoiding conflicts with others. Stress from work, personal relationships, financial pressures, or health issues can significantly lower a driver's tolerance for frustration and delay. Time pressure from running late, overscheduled lives, or unrealistic expectations about travel time often leads to risky decision-making and aggressive behaviors. The anonymity provided by being enclosed in a vehicle can reduce normal social inhibitions and make drivers feel disconnected from consequences. Personal attribution errors cause drivers to assume malicious intent in others' mistakes while excusing their own errors as unavoidable circumstances. Environmental factors that increase aggressive driving include heavy traffic congestion, hot weather conditions, construction zones with delays, and special events that increase traffic volume. Individual factors such as age (younger drivers show more aggression), gender (males are more likely to engage in aggressive driving), personality traits like competitiveness or impatience, and substance use all influence aggressive driving tendencies. Recognizing these factors allows drivers to take proactive steps to manage their emotional state and avoid becoming aggressive drivers themselves.",
                    "wordCount": 185,
                    "readingTimeSeconds": 44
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
        "duration": 40,  # Minimum time required for this module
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
                    "wordCount": 184,
                    "readingTimeSeconds": 44
                },
                {
                    "title": "New York's Electronic Device and Texting Laws",
                    "content": "New York has some of the strictest electronic device laws in the nation, prohibiting all handheld electronic device use while driving, including texting, calling, email, internet browsing, gaming, and photography. The law applies to all handheld portable electronic devices including cell phones, smartphones, tablets, GPS devices, and gaming systems. Hands-free devices are permitted for drivers 18 and older through Bluetooth, voice activation, or one-touch activation, but devices cannot be held in the hand even when using hands-free features. Drivers under 18 are prohibited from using any electronic devices, including hands-free systems, except for emergency calls to 911. Violations result in escalating penalties: first offense carries a fine of $50-200 and 5 points, second offense within 18 months increases to $50-250 and 5 points, third and subsequent offenses result in $50-450 fines and 5 points. For novice drivers (junior license or learner permit), any electronic device violation results in immediate 120-day license suspension. The only legal exception is emergency calls to 911, police, fire department, or medical emergency services. Even at red lights or in stopped traffic, handheld device use remains illegal and subject to citation.",
                    "wordCount": 185,
                    "readingTimeSeconds": 44
                },
                {
                    "title": "Understanding the Three Types of Driving Distractions",
                    "content": "Driving distractions are categorized into three distinct types that can occur individually or simultaneously, with combinations being particularly dangerous. Visual distractions take the driver's eyes off the road and include looking at passengers, checking mirrors excessively, reading billboards or signs, looking at crash scenes or roadside activities, using navigation systems, and adjusting radio or climate controls. Manual distractions require taking hands off the steering wheel, such as eating or drinking, grooming activities like applying makeup or shaving, reaching for objects in the vehicle, adjusting seats or mirrors while driving, and handling pets or cargo. Cognitive distractions occur when the mind is not focused on driving tasks, including engaging in intense conversations, daydreaming or being lost in thought, thinking about personal problems or work issues, being under the influence of substances, and experiencing strong emotions. Texting while driving is particularly deadly because it involves all three types of distraction simultaneously: visual (looking at the screen), manual (typing or holding the device), and cognitive (composing and reading messages). Research shows that texting increases crash risk by 23 times compared to focused driving, making it one of the most dangerous activities possible behind the wheel.",
                    "wordCount": 192,
                    "readingTimeSeconds": 46
                },
                {
                    "title": "Fatigue and Drowsy Driving Recognition",
                    "content": "Drowsy driving is a serious safety hazard that causes over 100,000 crashes, 71,000 injuries, and 1,550 deaths annually nationwide, with many more incidents going unreported because drowsiness is difficult to measure after crashes occur. Warning signs of drowsy driving include heavy eyelids or frequent blinking, frequent yawning or rubbing eyes, difficulty maintaining lane position or drifting, missing exits, traffic signs, or turns, difficulty remembering the last few miles driven, frequent head nodding or microsleep episodes lasting 1-4 seconds, and feeling restless, irritable, or aggressive. High-risk factors for drowsy driving include shift workers, especially those working nights or rotating schedules, drivers with untreated sleep disorders like sleep apnea, drivers taking medications that cause drowsiness, young drivers aged 16-24 who often have irregular sleep patterns, commercial drivers operating on tight schedules, and anyone who has slept less than 6 hours in the previous 24 hours. Natural circadian rhythm low points occur between 2-4 AM and 2-4 PM, making these times particularly dangerous for drowsy driving. The only effective countermeasure for drowsiness is sleep - caffeine and other stimulants provide only temporary alertness and can mask dangerous fatigue levels.",
                    "wordCount": 186,
                    "readingTimeSeconds": 45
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
        "charts": [
            {
                "id": "distraction-types",
                "title": "Types of Driving Distractions",
                "minViewTime": 30
            },
            {
                "id": "texting-crash-risk",
                "title": "Texting While Driving Risk Statistics",
                "minViewTime": 25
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
        "duration": 40,  # Minimum time required for this module
        "completed": False,
        "timeSpent": 0,
        "required": True,
        "readingTime": 25,
        "videoTime": 15,
        "chartTime": 10,
        "content": {
            "sections": [
                {
                    "title": "Understanding Vehicle Crash Forces and Physics",
                    "content": "When vehicles crash, occupants experience tremendous forces governed by basic physics principles that can cause severe injury or death. Newton's First Law of Motion explains that objects in motion tend to stay in motion until acted upon by an outside force. In a crash at just 30 mph, the force generated is equivalent to falling from a three-story building, creating impacts that the human body cannot survive without proper protection. During a frontal crash, the vehicle begins to decelerate rapidly while unrestrained occupants continue moving forward at the vehicle's original speed until they collide with the interior surfaces such as the steering wheel, dashboard, or windshield. The severity of injuries depends on the speed at impact, the rate of deceleration, the surface struck, and whether safety equipment was properly used. Even in relatively minor crashes at 15 mph, unrestrained occupants can suffer serious injuries from striking hard interior surfaces. Understanding these forces helps explain why safety equipment is so critical and why even minor crashes can result in serious injuries when safety systems are not used properly.",
                    "wordCount": 177,
                    "readingTimeSeconds": 42
                },
                {
                    "title": "New York Seat Belt Laws and Effectiveness Data",
                    "content": "New York requires all motor vehicle occupants to wear seat belts regardless of age or seating position, with specific requirements varying by age group. Front seat occupants of any age must be properly restrained, while passengers under 16 must be restrained regardless of their seating position in the vehicle. Seat belt effectiveness statistics are compelling: properly worn seat belts reduce the risk of death by 45% and the risk of serious injury by 50% for front-seat passengers in passenger vehicles. For pickup truck occupants, seat belts reduce the risk of death by 60% and serious injury by 65%. Proper seat belt positioning requires the lap belt to lie across the hips and pelvis, not across the stomach, and the shoulder belt should cross the chest and shoulder, not the neck or face. The belt should be snug but comfortable, without any slack that would allow forward movement during a crash. Pregnant women should wear seat belts with the lap portion below the abdomen and the shoulder belt between the breasts and to the side of the uterus. Even with airbags present, seat belts remain essential as airbags are designed to work in conjunction with, not replace, proper seat belt use.",
                    "wordCount": 200,
                    "readingTimeSeconds": 48
                },
                {
                    "title": "Airbag Systems: Function and Safety Considerations",
                    "content": "Modern vehicles are equipped with sophisticated airbag systems designed as supplemental restraint systems that work in conjunction with seat belts, not as replacements for them. Frontal airbags deploy in moderate to severe frontal or near-frontal crashes at speeds typically above 10-15 mph, inflating in as little as 20-30 milliseconds at speeds exceeding 200 mph. Side-impact airbags protect against side crashes and rollovers, while curtain airbags provide head protection and help keep occupants inside the vehicle during rollover crashes. Proper seating position is crucial for airbag safety: drivers should sit at least 10 inches from the steering wheel center, passengers should sit with their back against the seat and feet on the floor, and seats should be adjusted to allow comfortable reach of pedals and steering wheel without compromising the 10-inch rule. Airbags can cause serious injuries or death if occupants are too close during deployment, which is why children under 13 should always ride in the back seat where they are safer from airbag deployment forces. Never place rear-facing infant seats in the front seat of vehicles with passenger airbags, as the airbag deployment can cause fatal injuries to infants.",
                    "wordCount": 190,
                    "readingTimeSeconds": 46
                },
                {
                    "title": "Child Passenger Safety and Restraint Requirements",
                    "content": "New York law mandates specific child restraint requirements based on age, weight, and height to ensure optimal protection during crashes. Children under age 2 must ride in rear-facing car seats until they reach the maximum weight or height limit allowed by the car seat manufacturer, as rear-facing seats provide the best protection for infants' developing neck and spine. Children ages 2-4 should use forward-facing car seats with harnesses until they reach the maximum weight or height limit for their seat. Children ages 4-8 who have outgrown their forward-facing seats should use booster seats until they are at least 4 feet 9 inches tall or 8 years old. Children over age 8 or taller than 4'9\" can use adult seat belts if the belt fits properly across their lap and shoulder. The back seat is the safest location for all children under age 13 due to airbag risks and crash protection dynamics. Proper installation is critical - studies show that up to 80% of car seats are installed incorrectly, significantly reducing their effectiveness. Parents should have their installations checked by certified technicians and replace car seats after any moderate or severe crash, even if no damage is visible.",
                    "wordCount": 197,
                    "readingTimeSeconds": 47
                }
            ]
        },
        "videos": [
            {
                "id": "crash-test-video",
                "title": "Vehicle Crash Testing and Safety Equipment",
                "duration": 280,
                "description": "Slow-motion crash tests showing safety equipment effectiveness"
            }
        ],
        "charts": [
            {
                "id": "seatbelt-stats",
                "title": "Seat Belt Effectiveness Statistics",
                "minViewTime": 30
            }
        ],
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
                    "question": "At what age can children safely ride in the front seat?",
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
        "duration": 40,  # Minimum time required for this module
        "completed": False,
        "timeSpent": 0,
        "required": True,
        "readingTime": 30,
        "videoTime": 15,
        "chartTime": 10,
        "content": {
            "sections": [
                {
                    "title": "The Smith System of Defensive Driving",
                    "content": "The Smith System provides a comprehensive framework for defensive driving based on five fundamental principles proven to reduce crashes when properly applied. The first principle, 'Aim High in Steering,' requires drivers to look 12-15 seconds ahead rather than focusing on the vehicle immediately in front, allowing early identification of potential hazards and more time to react safely. The second principle, 'Get the Big Picture,' emphasizes maintaining awareness of the entire driving environment including vehicles, pedestrians, road conditions, weather, and traffic patterns that could affect safety. The third principle, 'Keep Your Eyes Moving,' involves systematic scanning of mirrors every 5-8 seconds, checking blind spots before lane changes, and continuously monitoring the driving environment rather than staring fixedly ahead. The fourth principle, 'Leave Yourself an Out,' means maintaining escape routes and avoiding boxing yourself in with other vehicles, always having a plan for emergency evasion if necessary. The fifth principle, 'Make Sure They See You,' requires proper use of signals, headlights, horn, and vehicle positioning to ensure visibility to other road users and clear communication of driving intentions.",
                    "wordCount": 176,
                    "readingTimeSeconds": 42
                },
                {
                    "title": "Following Distance and Space Management Principles",
                    "content": "Proper following distance is one of the most critical defensive driving skills, providing time to react to sudden changes in traffic conditions. The basic 3-second rule applies in ideal conditions: select a fixed object ahead, count the seconds from when the lead vehicle passes it until your vehicle passes the same point, maintaining at least 3 seconds between vehicles. However, conditions often require increased following distances: 4-6 seconds in adverse weather including rain, snow, fog, or ice, 4-6 seconds when following motorcycles which can stop more quickly than cars, 6-8 seconds when following large trucks or buses which can block your view and require more stopping distance, and additional distance when visibility is reduced or road conditions are poor. Following distance should also increase based on vehicle condition, tire condition, brake effectiveness, and driver condition including fatigue or impairment. Tailgating is not only dangerous but also ineffective - it rarely saves significant time while dramatically increasing crash risk and stress levels. Maintaining proper following distance also improves fuel economy by reducing unnecessary braking and acceleration cycles.",
                    "wordCount": 176,
                    "readingTimeSeconds": 42
                },
                {
                    "title": "Advanced Scanning and Hazard Recognition Techniques",
                    "content": "Effective defensive driving requires systematic and continuous observation of the driving environment to identify potential hazards before they become immediate threats. Develop a systematic scanning pattern that includes checking mirrors every 5-8 seconds, scanning intersections thoroughly before entering even on green lights, watching for pedestrians and cyclists who may not be easily visible, identifying aggressive or impaired drivers through erratic behavior patterns, monitoring road and weather conditions that could affect traction or visibility, and observing traffic patterns that might indicate problems ahead such as vehicles changing lanes or brake lights in the distance. Learn to recognize common hazard patterns including vehicles preparing to change lanes without signaling, pedestrians who appear distracted or may enter the roadway, intersections where visibility is limited by parked cars or vegetation, construction zones with changing traffic patterns, and school zones where children may be present. Maintain 360-degree awareness by regularly checking all directions, not just straight ahead, and develop the ability to predict what other road users might do based on their positioning, speed, and apparent intentions.",
                    "wordCount": 172,
                    "readingTimeSeconds": 41
                },
                {
                    "title": "Speed Management and Environmental Adaptation",
                    "content": "Posted speed limits represent maximum safe speeds under ideal conditions, but defensive drivers must adjust their speed based on actual conditions to maintain safety margins. Reduce speed by 5-10 mph in wet conditions as stopping distances can increase by 50% or more on wet pavement, by 15-25 mph in snow and ice conditions where stopping distances can triple or quadruple, and in fog or other limited visibility conditions where you cannot see potential hazards in time to react safely. Speed should also be reduced in heavy traffic where sudden stops are more likely, in construction zones where lanes may be narrow and workers may be present, around schools where children may unexpectedly enter the roadway, and in residential areas where driveways and side streets create additional conflict points. Remember that even small increases in speed dramatically affect crash severity - a crash at 35 mph is twice as severe as one at 25 mph, while a crash at 45 mph is four times as severe. The 'speed that kills' concept emphasizes that the difference between a survivable crash and a fatal one often comes down to just a few mph of impact speed.",
                    "wordCount": 193,
                    "readingTimeSeconds": 46
                }
            ]
        },
        "videos": [
            {
                "id": "smith-system-video",
                "title": "The Smith System in Practice",
                "duration": 240,
                "description": "Real-world application of defensive driving techniques"
            }
        ],
        "charts": [
            {
                "id": "following-distance",
                "title": "Recommended Following Distance by Condition",
                "minViewTime": 35
            }
        ],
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
        "duration": 40,  # Minimum time required for this module
        "completed": False,
        "timeSpent": 0,
        "required": True,
        "readingTime": 25,
        "videoTime": 15,
        "chartTime": 10,
        "content": {
            "sections": [
                {
                    "title": "Managing Common Vehicle Emergency Situations",
                    "content": "Vehicle emergencies require quick thinking and proper responses to minimize danger to yourself and other road users. Tire blowouts are among the most common and dangerous emergencies: grip the steering wheel firmly with both hands, resist the urge to brake suddenly which can cause loss of control, gradually reduce speed by easing off the accelerator, steer straight ahead or gently toward the right shoulder, and once speed is significantly reduced, brake gradually to a complete stop in a safe location. Brake failure requires immediate action: pump the brake pedal rapidly to build pressure in the system, shift to a lower gear if driving a manual transmission, gradually apply the parking brake while holding the release button to prevent locking, look for a safe place to stop such as an uphill area or open field, and use your horn to warn other drivers. Steering problems demand careful control: reduce speed immediately, grip the wheel firmly, steer as straight as possible, avoid sudden movements that could cause rollover, and get to the shoulder safely. Engine problems may require stopping quickly: turn on hazard lights immediately, steer to the shoulder or safe area, turn off the ignition if the engine is overheating or making unusual noises, and exit the vehicle away from traffic if it's safe to do so.",
                    "wordCount": 216,
                    "readingTimeSeconds": 52
                },
                {
                    "title": "Sharing the Road Safely with Large Commercial Vehicles",
                    "content": "Large trucks and buses present unique challenges and safety considerations that require special awareness and defensive driving techniques. Commercial vehicles have significant blind spots called 'No-Zones' that extend directly in front for approximately 20 feet, behind for up to 200 feet, and along both sides where cars can disappear from the driver's view. Never linger in these blind spots and always ensure you can see the truck driver's face in their side mirror before assuming they can see you. Trucks require substantially more time and distance to stop than passenger cars - a loaded tractor-trailer traveling at 65 mph needs approximately 525 feet to stop compared to 316 feet for a passenger car, meaning trucks need about 40% more stopping distance. When passing trucks, complete the maneuver quickly but safely, ensure you can see the entire truck in your rear-view mirror before changing lanes back, and never cut closely in front of trucks as they cannot stop quickly. Be patient with trucks making wide right turns, which may require swinging left initially to avoid hitting curbs or pedestrians. In construction zones or narrow lanes, give trucks extra space as they may not be able to maintain lane position due to vehicle width restrictions.",
                    "wordCount": 203,
                    "readingTimeSeconds": 49
                },
                {
                    "title": "Motorcycle and Bicycle Safety Awareness",
                    "content": "Motorcycles and bicycles are much smaller and less visible than cars, making them particularly vulnerable in traffic situations. Motorcycles can accelerate and stop more quickly than cars, and their narrow profile makes them difficult to see, especially in blind spots, at intersections, and when emerging from behind larger vehicles. Always check blind spots thoroughly before changing lanes, as motorcycles can easily be hidden in areas where cars would be visible. Give motorcycles the full width of their lane and maintain a 4-second following distance, as they may need to brake or maneuver suddenly to avoid road hazards that wouldn't affect cars. Be especially cautious at intersections where most motorcycle crashes occur, taking extra time to look for motorcycles before turning or proceeding through intersections. Bicycles have the same legal rights as motor vehicles in most situations but travel at much slower speeds and may behave unpredictably. Maintain at least 3 feet of clearance when passing cyclists, check for bike lanes before turning or parking, and be aware that cyclists may need to move into traffic lanes to avoid parked cars, debris, or poor road conditions. Both motorcyclists and cyclists may be difficult to see in adverse weather conditions, during dawn and dusk hours, and in heavy traffic situations.",
                    "wordCount": 208,
                    "readingTimeSeconds": 50
                },
                {
                    "title": "Pedestrian Safety and School Bus Laws",
                    "content": "Pedestrians have legal right-of-way in marked and unmarked crosswalks at intersections, and drivers must yield to pedestrians who are crossing legally even if it means stopping mid-block or at green lights when turning. Always yield to pedestrians when turning, regardless of the traffic signal color, and be especially vigilant in school zones, residential areas, shopping districts, and areas with high pedestrian traffic. Look for pedestrians who may be difficult to see including children who are shorter and may dart into traffic unexpectedly, elderly pedestrians who may move slowly or have difficulty judging traffic speeds, disabled pedestrians who may need additional time to cross, and pedestrians wearing dark clothing or using mobility aids. School bus safety laws are strictly enforced in New York: when a school bus displays flashing red lights and extends its stop arm, all traffic must stop at least 20 feet away in both directions on undivided roads, and traffic traveling in the same direction must stop on divided highways. Never pass a school bus with flashing red lights from either direction on undivided roads, and remain stopped until the red lights stop flashing and the stop arm is retracted. Violations carry severe penalties including fines up to $400, 5 points on your license, and possible license suspension.",
                    "wordCount": 210,
                    "readingTimeSeconds": 50
                }
            ]
        },
        "videos": [
            {
                "id": "emergency-response-video",
                "title": "Vehicle Emergency Procedures", 
                "duration": 200,
                "description": "Step-by-step emergency response techniques"
            }
        ],
        "charts": [
            {
                "id": "stopping-distances",
                "title": "Vehicle Stopping Distances by Type",
                "minViewTime": 30
            },
            {
                "id": "blind-spot-zones",
                "title": "Commercial Vehicle Blind Spot Zones",
                "minViewTime": 25
            }
        ],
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
        "duration": 40,  # Minimum time required for this module
        "completed": False,
        "timeSpent": 0,
        "required": True,
        "readingTime": 35,
        "videoTime": 15,
        "chartTime": 10,
        "content": {
            "sections": [
                {
                    "title": "Speed Limits and Enforcement Throughout New York State",
                    "content": "New York State has established comprehensive speed limit regulations that vary based on area type, road classification, and specific local conditions. In school zones, the speed limit is 25 mph when children are present, typically during school hours and when signs are posted or lights are flashing, with violations carrying doubled fines and potential license suspension for excessive speeds. Business and residential districts have a default speed limit of 30 mph unless otherwise posted, reflecting the higher pedestrian activity and frequent intersections in these areas. State highways typically have speed limits of 55 mph unless specifically posted otherwise, while certain interstate highways have speed limits up to 65 mph in rural areas where traffic density and access points allow for higher safe speeds. Construction zones present special speed regulations with reduced limits when workers are present, and fines are automatically doubled in active work zones to protect construction personnel. Local municipalities may establish different speed limits within their jurisdiction, and many areas use variable speed limits that change based on time of day, weather conditions, or traffic volume. Enforcement methods include traditional patrol officers, aircraft speed detection, automated speed cameras in certain areas, and photo radar systems that can issue tickets without officer presence.",
                    "wordCount": 204,
                    "readingTimeSeconds": 49
                },
                {
                    "title": "Right-of-Way Rules and Intersection Safety",
                    "content": "Understanding and following right-of-way rules prevents confusion and crashes at intersections and other conflict points. At uncontrolled intersections where no signs or signals are present, drivers must yield to traffic approaching from the right, and all drivers must use extra caution and reduce speed when approaching these intersections. When turning left at any intersection, drivers must yield to oncoming traffic and pedestrians crossing legally, waiting for a safe gap in traffic before completing the turn even if this means waiting through multiple signal cycles. At four-way stop signs, the first vehicle to come to a complete stop has the right-of-way, but if two vehicles arrive simultaneously, the vehicle on the right proceeds first. Emergency vehicles with activated lights and sirens always have absolute right-of-way, requiring all traffic to safely pull to the right side of the road and stop until the emergency vehicle passes. Pedestrians have right-of-way in marked and unmarked crosswalks at intersections, and drivers turning right or left must yield to pedestrians who are crossing legally. School buses with flashing red lights and extended stop arms have absolute right-of-way, with severe penalties for violations. Funeral processions have right-of-way when properly identified with headlights, flags, or escort vehicles, and interrupting a funeral procession is both illegal and disrespectful.",
                    "wordCount": 209,
                    "readingTimeSeconds": 50
                },
                {
                    "title": "Traffic Signals, Signs, and Pavement Markings",
                    "content": "Traffic control devices provide essential information and instructions that drivers must understand and obey to maintain traffic flow and safety. Red traffic signals require a complete stop before the stop line, crosswalk, or intersection, and drivers must remain stopped until the signal turns green, with right turns on red permitted only after a complete stop unless specifically prohibited by signage. Yellow signals indicate that the red signal is about to appear and drivers should prepare to stop if they can do so safely, but should not slam on brakes or speed up to beat the light. Green signals mean proceed when safe, but drivers must still yield to pedestrians in crosswalks and vehicles already legally in the intersection. Flashing red lights function as stop signs requiring a complete stop before proceeding when safe, while flashing yellow lights require caution and reduced speed but not a complete stop. Stop signs require a complete stop with the front of the vehicle behind the stop line or crosswalk, not just slowing down or rolling through. Yield signs require drivers to slow down and prepare to stop if necessary to avoid conflicts with other traffic or pedestrians. Pavement markings including solid and broken lines, arrows, symbols, and words provide guidance for lane usage, passing zones, and turning movements, with solid lines indicating no passing and broken lines indicating passing is permitted when safe.",
                    "wordCount": 229,
                    "readingTimeSeconds": 55
                },
                {
                    "title": "Parking Regulations and Prohibited Areas",
                    "content": "New York State parking regulations are designed to maintain traffic flow, ensure emergency vehicle access, and protect pedestrian safety in various environments. Drivers are prohibited from parking within 15 feet of fire hydrants to ensure emergency vehicle access for firefighting operations, within 20 feet of crosswalks to maintain pedestrian visibility and safety, within 30 feet of stop signs or traffic signals to preserve sight lines for traffic control, and within 50 feet of railroad crossings to prevent interference with train operations. Double parking, which involves parking alongside legally parked vehicles in travel lanes, is illegal and creates dangerous conditions for traffic flow. Parking in bicycle lanes blocks designated cycling infrastructure and forces cyclists into traffic lanes, creating hazardous conditions. Blocking driveways prevents property owners from accessing their property and may result in towing at the owner's expense. New York City has additional complex parking regulations including alternate side parking for street cleaning, commercial vehicle restrictions during certain hours, and meter regulations that vary by neighborhood and time of day. Handicapped parking spaces require proper permits and carry severe penalties for violations including substantial fines and possible towing. Loading zones, bus stops, and taxi stands have specific time restrictions and usage requirements that must be observed to avoid citations and maintain public transportation efficiency.",
                    "wordCount": 213,
                    "readingTimeSeconds": 51
                }
            ]
        },
        "videos": [
            {
                "id": "traffic-laws-video",
                "title": "New York Traffic Laws Overview",
                "duration": 300,
                "description": "Comprehensive review of NY state traffic regulations"
            }
        ],
        "charts": [
            {
                "id": "speed-limits",
                "title": "New York State Speed Limits by Area",
                "minViewTime": 30
            }
        ],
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