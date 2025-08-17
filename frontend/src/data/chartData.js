// Interactive charts and graphs data for NYS IPIRP course
// These provide visual learning aids as required by DMV educational standards

export const trafficCrashStatistics = {
  id: 'crash-stats',
  title: 'New York State Traffic Crash Statistics (Annual)',
  type: 'bar',
  minViewTime: 45,
  data: [
    {
      label: 'Total Crashes',
      value: 300000,
      description: 'Approximately 300,000 traffic crashes occur annually in New York State'
    },
    {
      label: 'Injuries',
      value: 150000,
      description: 'Over 150,000 people are injured in traffic crashes each year'
    },
    {
      label: 'Fatalities',
      value: 1000,
      description: 'More than 1,000 people lose their lives in traffic crashes annually'
    },
    {
      label: 'Property Damage Only',
      value: 148000,
      description: 'Crashes with property damage but no injuries'
    }
  ]
};

export const crashCauses = {
  id: 'crash-causes',
  title: 'Leading Causes of Fatal Crashes in New York',
  type: 'pie',
  minViewTime: 40,
  data: [
    {
      label: 'Speeding',
      value: 30,
      description: 'Speed-related crashes are the leading cause of traffic fatalities'
    },
    {
      label: 'Distracted Driving',
      value: 25,
      description: 'Cell phone use, texting, and other distractions contribute significantly'
    },
    {
      label: 'Impaired Driving',
      value: 20,
      description: 'Alcohol and drug-impaired driving remains a major factor'
    },
    {
      label: 'Following Too Closely',
      value: 15,
      description: 'Tailgating and inadequate following distance'
    },
    {
      label: 'Other Factors',
      value: 10,
      description: 'Weather, road conditions, and other contributing factors'
    }
  ]
};

export const bacLevelsChart = {
  id: 'bac-levels',
  title: 'Blood Alcohol Concentration (BAC) Legal Limits in NY',
  type: 'bar',
  minViewTime: 35,
  data: [
    {
      label: 'Standard Drivers (21+)',
      value: 0.08,
      description: 'Legal BAC limit for drivers 21 and older'
    },
    {
      label: 'Commercial Drivers',
      value: 0.04,
      description: 'Lower BAC limit for commercial vehicle operators'
    },
    {
      label: 'Drivers Under 21',
      value: 0.02,
      description: 'Zero tolerance policy for underage drivers'
    },
    {
      label: 'Aggravated DWI',
      value: 0.18,
      description: 'Higher BAC level resulting in enhanced penalties'
    }
  ]
};

export const speedLimitsChart = {
  id: 'speed-limits',
  title: 'New York State Speed Limits by Area Type',
  type: 'bar',
  minViewTime: 30,
  data: [
    {
      label: 'School Zones',
      value: 25,
      description: 'Speed limit when children are present'
    },
    {
      label: 'Business Districts',
      value: 30,
      description: 'Standard speed limit in commercial areas'
    },
    {
      label: 'Residential Areas',
      value: 30,
      description: 'Typical speed limit in neighborhoods'
    },
    {
      label: 'Rural Highways',
      value: 55,
      description: 'Default speed limit on rural roads'
    },
    {
      label: 'Interstate Highways',
      value: 65,
      description: 'Maximum speed limit on certain interstates'
    }
  ]
};

export const crashTimeDistribution = {
  id: 'crash-time',
  title: 'Traffic Crashes by Time of Day',
  type: 'bar',
  minViewTime: 40,
  data: [
    {
      label: '6-9 AM',
      value: 15,
      description: 'Morning rush hour crash percentage'
    },
    {
      label: '9 AM-12 PM',
      value: 12,
      description: 'Mid-morning traffic crash rate'
    },
    {
      label: '12-3 PM',
      value: 18,
      description: 'Afternoon peak crash period'
    },
    {
      label: '3-6 PM',
      value: 25,
      description: 'Evening rush hour - highest crash rate'
    },
    {
      label: '6-9 PM',
      value: 20,
      description: 'Early evening crash occurrence'
    },
    {
      label: '9 PM-6 AM',
      value: 10,
      description: 'Overnight crash percentage'
    }
  ]
};

export const followingDistanceChart = {
  id: 'following-distance',
  title: 'Recommended Following Distance by Condition',
  type: 'bar',
  minViewTime: 35,
  data: [
    {
      label: 'Normal Conditions',
      value: 3,
      description: '3-second rule for ideal driving conditions'
    },
    {
      label: 'Rain/Wet Roads',
      value: 4,
      description: 'Increased following distance in wet conditions'
    },
    {
      label: 'Snow/Ice',
      value: 6,
      description: 'Extended following distance in winter conditions'
    },
    {
      label: 'Heavy Traffic',
      value: 4,
      description: 'Additional space needed in congested areas'
    },
    {
      label: 'Following Motorcycles',
      value: 4,
      description: 'Extra space for motorcycle safety'
    }
  ]
};

export const seatbeltEffectiveness = {
  id: 'seatbelt-stats',
  title: 'Seat Belt Effectiveness in Preventing Injuries',
  type: 'pie',
  minViewTime: 30,
  data: [
    {
      label: 'Death Reduction',
      value: 45,
      description: '45% reduction in death risk for front-seat passengers'
    },
    {
      label: 'Serious Injury Reduction',
      value: 50,
      description: '50% reduction in serious injury risk'
    },
    {
      label: 'Minor Injury Reduction',
      value: 65,
      description: '65% reduction in minor injuries'
    },
    {
      label: 'Ejection Prevention',
      value: 99,
      description: '99% effective in preventing ejection from vehicle'
    }
  ]
};

export const aggressiveDrivingBehaviors = {
  id: 'aggressive-driving',
  title: 'Most Common Aggressive Driving Behaviors in NY',
  type: 'bar',
  minViewTime: 35,
  data: [
    {
      label: 'Speeding',
      value: 35,
      description: 'Exceeding posted speed limits or driving too fast for conditions'
    },
    {
      label: 'Tailgating',
      value: 28,
      description: 'Following too closely behind other vehicles'
    },
    {
      label: 'Unsafe Lane Changes',
      value: 20,
      description: 'Changing lanes without proper signaling or clearance'
    },
    {
      label: 'Running Red Lights',
      value: 12,
      description: 'Disregarding traffic signals and signs'
    },
    {
      label: 'Road Rage',
      value: 5,
      description: 'Intentional acts of aggression toward other drivers'
    }
  ]
};

// Video content data for IPIRP compliance
export const videoContent = [
  {
    id: 'intro-video',
    title: 'Introduction to Defensive Driving',
    duration: 180, // 3 minutes
    moduleId: 1,
    description: 'Overview of defensive driving principles and benefits'
  },
  {
    id: 'crash-scene-video',
    title: 'Understanding Traffic Crash Scenes',
    duration: 240, // 4 minutes
    moduleId: 1,
    description: 'Visual analysis of traffic crash scenarios and prevention'
  },
  {
    id: 'dwi-consequences-video',
    title: 'DWI: Real Consequences',
    duration: 300, // 5 minutes
    moduleId: 2,
    description: 'Documentary-style presentation of DWI impact'
  },
  {
    id: 'bac-demonstration-video',
    title: 'Blood Alcohol Concentration Effects',
    duration: 200, // 3:20 minutes
    moduleId: 2,
    description: 'Visual demonstration of BAC levels and impairment'
  },
  {
    id: 'road-rage-scenarios-video',
    title: 'Managing Road Rage Situations',
    duration: 220, // 3:40 minutes
    moduleId: 3,
    description: 'Role-playing scenarios for handling aggressive drivers'
  },
  {
    id: 'distraction-effects-video',
    title: 'The Impact of Distracted Driving',
    duration: 260, // 4:20 minutes
    moduleId: 4,
    description: 'Demonstration of reaction time with various distractions'
  },
  {
    id: 'crash-test-video',
    title: 'Vehicle Crash Testing and Safety Equipment',
    duration: 280, // 4:40 minutes
    moduleId: 5,
    description: 'Slow-motion crash tests showing safety equipment effectiveness'
  },
  {
    id: 'smith-system-video',
    title: 'The Smith System in Practice',
    duration: 240, // 4 minutes
    moduleId: 6,
    description: 'Real-world application of defensive driving techniques'
  },
  {
    id: 'emergency-response-video',
    title: 'Vehicle Emergency Procedures',
    duration: 200, // 3:20 minutes
    moduleId: 7,
    description: 'Step-by-step emergency response techniques'
  },
  {
    id: 'traffic-laws-video',
    title: 'New York Traffic Laws Overview',
    duration: 300, // 5 minutes
    moduleId: 8,
    description: 'Comprehensive review of NY state traffic regulations'
  }
];

export const getAllCharts = () => [
  trafficCrashStatistics,
  crashCauses,
  bacLevelsChart,
  speedLimitsChart,
  crashTimeDistribution,
  followingDistanceChart,
  seatbeltEffectiveness,
  aggressiveDrivingBehaviors
];

export const getChartsByModule = (moduleId) => {
  const moduleCharts = {
    1: [trafficCrashStatistics, crashCauses, crashTimeDistribution],
    2: [bacLevelsChart],
    3: [aggressiveDrivingBehaviors],
    4: [], // Distraction module - no specific charts
    5: [seatbeltEffectiveness],
    6: [followingDistanceChart],
    7: [], // Emergency module - no specific charts
    8: [speedLimitsChart]
  };
  
  return moduleCharts[moduleId] || [];
};

export const getVideosByModule = (moduleId) => {
  return videoContent.filter(video => video.moduleId === moduleId);
};