// Mock data for defensive driving course
export const courseModules = [
  {
    id: 1,
    title: "Introduction to Defensive Driving",
    duration: 45, // minutes
    completed: false,
    timeSpent: 0,
    content: {
      sections: [
        {
          title: "What is Defensive Driving?",
          content: "Defensive driving is a set of skills and techniques that help drivers reduce risk by anticipating dangerous situations and making safe, well-informed decisions. It goes beyond basic traffic laws and emphasizes proactive safety measures."
        },
        {
          title: "Benefits of Defensive Driving",
          content: "Completing this course may help you reduce points on your driving record, lower insurance premiums, and most importantly, become a safer driver. In New York State, successful completion can reduce up to 4 points from your driving record."
        },
        {
          title: "Course Requirements",
          content: "You must spend at least 45 minutes on this module and pass the quiz with 80% or higher. The course is designed to meet New York State DMV requirements for defensive driving education."
        }
      ]
    },
    quiz: {
      questions: [
        {
          id: 1,
          question: "What is the primary goal of defensive driving?",
          options: [
            "To drive faster",
            "To reduce risk and anticipate dangerous situations",
            "To ignore traffic laws",
            "To save fuel"
          ],
          correctAnswer: 1,
          explanation: "Defensive driving focuses on reducing risk by anticipating dangerous situations and making informed decisions."
        },
        {
          id: 2,
          question: "How many points can be reduced from your NY driving record?",
          options: ["2 points", "3 points", "4 points", "5 points"],
          correctAnswer: 2,
          explanation: "New York State allows up to 4 points to be reduced from your driving record upon successful completion."
        }
      ]
    }
  },
  {
    id: 2,
    title: "New York Traffic Laws",
    duration: 60,
    completed: false,
    timeSpent: 0,
    content: {
      sections: [
        {
          title: "Speed Limits and Regulations",
          content: "New York has various speed limits depending on the area: 25 mph in school zones, 30 mph in business districts, 55 mph on highways unless otherwise posted. Speed limits are designed to ensure safety and must be followed regardless of traffic conditions."
        },
        {
          title: "Right-of-Way Rules",
          content: "Understanding right-of-way prevents accidents. Yield to pedestrians in crosswalks, vehicles already in intersections, and emergency vehicles. When in doubt, yield - it's better to be safe than sorry."
        },
        {
          title: "Cell Phone and Texting Laws",
          content: "New York prohibits handheld cell phone use and texting while driving. Hands-free devices are allowed for drivers 18 and older. Violations result in fines and points on your license."
        }
      ]
    },
    quiz: {
      questions: [
        {
          id: 1,
          question: "What is the speed limit in NYC school zones?",
          options: ["20 mph", "25 mph", "30 mph", "35 mph"],
          correctAnswer: 1,
          explanation: "School zones in New York have a 25 mph speed limit to protect children."
        },
        {
          id: 2,
          question: "Are hands-free devices allowed while driving in NY?",
          options: [
            "No, never",
            "Yes, for all drivers",
            "Yes, for drivers 18 and older",
            "Only for emergencies"
          ],
          correctAnswer: 2,
          explanation: "Hands-free devices are permitted for drivers 18 years and older in New York."
        }
      ]
    }
  },
  {
    id: 3,
    title: "Safe Driving Techniques",
    duration: 50,
    completed: false,
    timeSpent: 0,
    content: {
      sections: [
        {
          title: "The 3-Second Following Rule",
          content: "Maintain at least a 3-second following distance behind the vehicle ahead. In adverse conditions, increase this to 4-6 seconds. This gives you time to react to sudden stops or emergencies."
        },
        {
          title: "Scanning and Awareness",
          content: "Continuously scan your environment - check mirrors every 5-8 seconds, look ahead 12-15 seconds, and be aware of your blind spots. Stay alert to pedestrians, cyclists, and other potential hazards."
        },
        {
          title: "Weather Driving Conditions",
          content: "Adjust your driving for weather conditions. In rain, snow, or fog, reduce speed, increase following distance, and use appropriate lighting. Never use cruise control in wet conditions."
        }
      ]
    },
    quiz: {
      questions: [
        {
          id: 1,
          question: "What is the minimum following distance in good conditions?",
          options: ["1 second", "2 seconds", "3 seconds", "4 seconds"],
          correctAnswer: 2,
          explanation: "The 3-second rule provides adequate time to react to the vehicle ahead in normal conditions."
        },
        {
          id: 2,
          question: "How often should you check your mirrors?",
          options: ["Every 2-3 seconds", "Every 5-8 seconds", "Every 10 seconds", "Only when changing lanes"],
          correctAnswer: 1,
          explanation: "Checking mirrors every 5-8 seconds helps maintain awareness of your surroundings."
        }
      ]
    }
  },
  {
    id: 4,
    title: "Hazard Recognition",
    duration: 55,
    completed: false,
    timeSpent: 0,
    content: {
      sections: [
        {
          title: "Identifying Road Hazards",
          content: "Learn to spot potential dangers: aggressive drivers, pedestrians not paying attention, cyclists, road construction, weather conditions, and vehicle malfunctions. Early recognition allows for preventive action."
        },
        {
          title: "Managing Intersections",
          content: "Intersections are high-risk areas. Always look both ways, even on green lights. Watch for red-light runners, pedestrians, and vehicles making turns. Approach with caution and be prepared to stop."
        },
        {
          title: "Highway Driving Safety",
          content: "Highway driving requires different skills: proper merging, maintaining speed, using turn signals early, and managing blind spots. Be especially careful around large trucks and motorcycles."
        }
      ]
    },
    quiz: {
      questions: [
        {
          id: 1,
          question: "When should you be most cautious at intersections?",
          options: ["Only on red lights", "Only when turning", "Always, regardless of light color", "Only during rush hour"],
          correctAnswer: 2,
          explanation: "Always approach intersections with caution, as they are high-risk areas for accidents."
        },
        {
          id: 2,
          question: "What should you do when merging onto a highway?",
          options: [
            "Stop and wait for an opening",
            "Match the speed of traffic and merge smoothly",
            "Merge slowly regardless of traffic speed",
            "Force your way into traffic"
          ],
          correctAnswer: 1,
          explanation: "Match the speed of highway traffic and merge smoothly using acceleration lanes."
        }
      ]
    }
  }
];

export const finalExam = {
  title: "Final Assessment",
  duration: 30,
  passingScore: 80,
  questions: [
    {
      id: 1,
      question: "What is the primary benefit of completing a defensive driving course in NY?",
      options: [
        "Getting a new license",
        "Reducing points and potentially lowering insurance",
        "Increasing speed limits",
        "Avoiding all traffic laws"
      ],
      correctAnswer: 1
    },
    {
      id: 2,
      question: "In New York, what is the speed limit in school zones?",
      options: ["20 mph", "25 mph", "30 mph", "35 mph"],
      correctAnswer: 1
    },
    {
      id: 3,
      question: "The 3-second following rule should be increased to how many seconds in bad weather?",
      options: ["3-4 seconds", "4-6 seconds", "6-8 seconds", "8-10 seconds"],
      correctAnswer: 1
    },
    {
      id: 4,
      question: "Handheld cell phone use while driving in NY is:",
      options: [
        "Always permitted",
        "Prohibited for all drivers",
        "Permitted only for emergencies",
        "Permitted with speaker phone"
      ],
      correctAnswer: 1
    },
    {
      id: 5,
      question: "When approaching an intersection with a green light, you should:",
      options: [
        "Speed up to get through quickly",
        "Maintain speed without looking",
        "Slow down and check both directions",
        "Stop completely"
      ],
      correctAnswer: 2
    },
    {
      id: 6,
      question: "How often should you check your mirrors while driving?",
      options: ["Every 2-3 seconds", "Every 5-8 seconds", "Every 10 seconds", "Only when changing lanes"],
      correctAnswer: 1
    },
    {
      id: 7,
      question: "What should you do when merging onto a highway?",
      options: [
        "Stop and wait for an opening",
        "Match traffic speed and merge smoothly",
        "Merge slowly regardless of traffic",
        "Use the shoulder to pass"
      ],
      correctAnswer: 1
    },
    {
      id: 8,
      question: "The best way to handle an aggressive driver is to:",
      options: [
        "Challenge them back",
        "Speed up to get away",
        "Stay calm and give them space",
        "Make eye contact"
      ],
      correctAnswer: 2
    },
    {
      id: 9,
      question: "When should you use cruise control?",
      options: [
        "In all weather conditions",
        "Only in dry, clear conditions",
        "Only in heavy traffic",
        "Never"
      ],
      correctAnswer: 1
    },
    {
      id: 10,
      question: "What is the main purpose of defensive driving?",
      options: [
        "To drive faster than others",
        "To anticipate and avoid dangerous situations",
        "To ignore traffic signals",
        "To save fuel"
      ],
      correctAnswer: 1
    }
  ]
};