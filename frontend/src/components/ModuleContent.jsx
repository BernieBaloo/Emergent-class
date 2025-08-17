import React, { useState, useEffect } from 'react';
import { Clock, CheckCircle, ArrowRight, Book, Play, BarChart3 } from 'lucide-react';
import { Button } from './ui/button';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';
import { Progress } from './ui/progress';
import { Tabs, TabsContent, TabsList, TabsTrigger } from './ui/tabs';
import Quiz from './Quiz';
import VideoPlayer from './VideoPlayer';
import InteractiveChart from './InteractiveChart';
import { calculateReadingTime, formatReadingTime, hasMetMinimumTime } from '../utils/readingTime';
import { getChartsByModule, getVideosByModule } from '../data/chartData';

const ModuleContent = ({ 
  module, 
  onComplete, 
  onTimeUpdate, 
  onQuizSubmit,
  isCompleted 
}) => {
  const [currentSection, setCurrentSection] = useState(0);
  const [showQuiz, setShowQuiz] = useState(false);
  const [timeSpent, setTimeSpent] = useState(module.timeSpent || 0);
  const [sessionStartTime, setSessionStartTime] = useState(Date.now());
  const [readingTime, setReadingTime] = useState({});
  const [videoProgress, setVideoProgress] = useState({});
  const [chartProgress, setChartProgress] = useState({});
  const [activeTab, setActiveTab] = useState('content');

  // Calculate required reading times for each section
  useEffect(() => {
    const sectionReadingTimes = {};
    module.content.sections.forEach((section, index) => {
      const requiredTime = section.readingTimeSeconds || calculateReadingTime(section.content);
      sectionReadingTimes[index] = {
        required: requiredTime,
        spent: 0
      };
    });
    setReadingTime(sectionReadingTimes);
  }, [module.content.sections]);

  useEffect(() => {
    setSessionStartTime(Date.now());
    setCurrentSection(0);
    setShowQuiz(false);
    setTimeSpent(module.timeSpent || 0);
    setActiveTab('content');
  }, [module.id]);

  useEffect(() => {
    const interval = setInterval(() => {
      const newTimeSpent = Math.floor((Date.now() - sessionStartTime) / 1000 / 60) + (module.timeSpent || 0);
      setTimeSpent(newTimeSpent);
      onTimeUpdate(module.id, newTimeSpent);

      // Update reading time for current section
      if (activeTab === 'content') {
        setReadingTime(prev => ({
          ...prev,
          [currentSection]: {
            ...prev[currentSection],
            spent: prev[currentSection]?.spent + 1 || 1
          }
        }));
      }
    }, 1000); // Update every second for more accurate tracking

    return () => clearInterval(interval);
  }, [module.id, sessionStartTime, onTimeUpdate, module.timeSpent, currentSection, activeTab]);

  const formatTime = (minutes) => {
    if (minutes < 60) return `${minutes}m`;
    const hours = Math.floor(minutes / 60);
    const mins = minutes % 60;
    return `${hours}h ${mins}m`;
  };

  // Get videos and charts for this module
  const moduleVideos = module.videos || getVideosByModule(module.id);
  const moduleCharts = module.charts || getChartsByModule(module.id);

  // Check if all requirements are met
  const readingRequirementsMet = Object.values(readingTime).every(rt => 
    hasMetMinimumTime(rt.spent, rt.required)
  );
  
  const videoRequirementsMet = moduleVideos.length === 0 || 
    moduleVideos.every(video => videoProgress[video.id]?.completed);
    
  const chartRequirementsMet = moduleCharts.length === 0 || 
    moduleCharts.every(chart => chartProgress[chart.id]?.completed);

  const canTakeQuiz = timeSpent >= module.duration && 
    readingRequirementsMet && 
    videoRequirementsMet && 
    chartRequirementsMet;

  const progressPercentage = Math.min((timeSpent / module.duration) * 100, 100);

  const handleNextSection = () => {
    if (currentSection < module.content.sections.length - 1) {
      setCurrentSection(currentSection + 1);
    }
  };

  const handlePreviousSection = () => {
    if (currentSection > 0) {
      setCurrentSection(currentSection - 1);
    }
  };

  const handleQuizComplete = async (passed, result) => {
    if (passed) {
      onComplete(module.id);
    }
    setShowQuiz(false);
  };

  const handleQuizSubmit = async (answers) => {
    try {
      const result = await onQuizSubmit(module.id, answers, timeSpent);
      return result;
    } catch (err) {
      console.error('Failed to submit quiz:', err);
      throw err;
    }
  };

  const handleVideoTimeUpdate = (videoId, currentTime) => {
    setVideoProgress(prev => ({
      ...prev,
      [videoId]: {
        ...prev[videoId],
        currentTime
      }
    }));
  };

  const handleVideoComplete = (videoId) => {
    setVideoProgress(prev => ({
      ...prev,
      [videoId]: {
        ...prev[videoId],
        completed: true
      }
    }));
  };

  const handleChartTimeComplete = (chartId) => {
    setChartProgress(prev => ({
      ...prev,
      [chartId]: {
        completed: true
      }
    }));
  };

  if (showQuiz) {
    return (
      <Quiz
        questions={module.quiz.questions}
        moduleTitle={module.title}
        onComplete={handleQuizComplete}
        onBack={() => setShowQuiz(false)}
        onSubmit={handleQuizSubmit}
      />
    );
  }

  const currentSectionData = module.content.sections[currentSection];
  const currentReadingTime = readingTime[currentSection];

  return (
    <div className="flex-1 overflow-y-auto bg-white">
      <div className="max-w-6xl mx-auto p-8">
        {/* Header */}
        <div className="mb-8">
          <div className="flex items-center gap-3 mb-4">
            <Book className="w-6 h-6 text-blue-600" />
            <div>
              <h1 className="text-2xl font-bold text-slate-900">
                Module {module.id}: {module.title}
              </h1>
              <p className="text-slate-600">
                Required time: {formatTime(module.duration)} | 
                Reading: {formatTime(module.readingTime || 30)} | 
                Videos: {formatTime(module.videoTime || 0)} | 
                Charts: {formatTime(module.chartTime || 0)}
              </p>
            </div>
          </div>

          {/* Progress Card */}
          <Card className="bg-gradient-to-r from-blue-50 to-indigo-50 border-blue-200">
            <CardContent className="p-6">
              <div className="flex items-center justify-between mb-4">
                <div className="flex items-center gap-2">
                  <Clock className="w-5 h-5 text-blue-600" />
                  <span className="font-medium text-slate-800">
                    Total Progress: {formatTime(timeSpent)} / {formatTime(module.duration)}
                  </span>
                </div>
                {isCompleted && (
                  <div className="flex items-center gap-2 text-green-600">
                    <CheckCircle className="w-5 h-5" />
                    <span className="font-medium">Completed</span>
                  </div>
                )}
              </div>
              <Progress value={progressPercentage} className="h-3" />
              
              {/* Requirement Status */}
              <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mt-4 text-sm">
                <div className={`flex items-center gap-2 ${readingRequirementsMet ? 'text-green-600' : 'text-amber-600'}`}>
                  <Book className="w-4 h-4" />
                  <span>Reading: {readingRequirementsMet ? '✓' : 'In Progress'}</span>
                </div>
                <div className={`flex items-center gap-2 ${videoRequirementsMet ? 'text-green-600' : 'text-amber-600'}`}>
                  <Play className="w-4 h-4" />
                  <span>Videos: {videoRequirementsMet ? '✓' : `${Object.values(videoProgress).filter(v => v?.completed).length}/${moduleVideos.length}`}</span>
                </div>
                <div className={`flex items-center gap-2 ${chartRequirementsMet ? 'text-green-600' : 'text-amber-600'}`}>
                  <BarChart3 className="w-4 h-4" />
                  <span>Charts: {chartRequirementsMet ? '✓' : `${Object.values(chartProgress).filter(c => c?.completed).length}/${moduleCharts.length}`}</span>
                </div>
                <div className={`flex items-center gap-2 ${canTakeQuiz ? 'text-green-600' : 'text-slate-500'}`}>
                  <CheckCircle className="w-4 h-4" />
                  <span>Quiz: {canTakeQuiz ? 'Available' : 'Locked'}</span>
                </div>
              </div>

              <p className="text-sm text-slate-600 mt-2">
                {canTakeQuiz 
                  ? "✓ All IPIRP requirements met - Quiz available" 
                  : "Complete all reading, videos, and charts to unlock quiz"
                }
              </p>
            </CardContent>
          </Card>
        </div>

        {/* Main Content Tabs */}
        <Tabs value={activeTab} onValueChange={setActiveTab}>
          <TabsList className="grid w-full grid-cols-3">
            <TabsTrigger value="content">Reading Content</TabsTrigger>
            <TabsTrigger value="videos">Educational Videos ({moduleVideos.length})</TabsTrigger>
            <TabsTrigger value="charts">Interactive Charts ({moduleCharts.length})</TabsTrigger>
          </TabsList>

          <TabsContent value="content" className="mt-6">
            {/* Reading Content */}
            <Card className="mb-8">
              <CardHeader>
                <CardTitle className="flex items-center justify-between">
                  <span>{currentSectionData.title}</span>
                  <div className="text-sm font-normal text-slate-500">
                    Section {currentSection + 1} of {module.content.sections.length}
                    {currentReadingTime && (
                      <div className="text-xs mt-1">
                        Reading: {formatReadingTime(currentReadingTime.spent)} / {formatReadingTime(currentReadingTime.required)}
                      </div>
                    )}
                  </div>
                </CardTitle>
              </CardHeader>
              <CardContent className="p-6">
                <div className="prose max-w-none">
                  <p className="text-slate-700 leading-relaxed text-lg">
                    {currentSectionData.content}
                  </p>
                </div>
                
                {/* Reading Progress for Current Section */}
                {currentReadingTime && (
                  <div className="mt-6 p-4 bg-blue-50 border border-blue-200 rounded-lg">
                    <div className="flex items-center justify-between mb-2">
                      <span className="text-sm font-medium text-blue-800">
                        Reading Time Progress
                      </span>
                      <span className="text-sm text-blue-600">
                        {Math.min(Math.round((currentReadingTime.spent / currentReadingTime.required) * 100), 100)}%
                      </span>
                    </div>
                    <Progress 
                      value={Math.min((currentReadingTime.spent / currentReadingTime.required) * 100, 100)}
                      className="h-2"
                    />
                    <p className="text-xs text-blue-700 mt-2">
                      {hasMetMinimumTime(currentReadingTime.spent, currentReadingTime.required)
                        ? "✓ Minimum reading time completed for this section"
                        : `Continue reading for ${formatReadingTime(currentReadingTime.required - currentReadingTime.spent)} more`
                      }
                    </p>
                  </div>
                )}
              </CardContent>
            </Card>

            {/* Navigation */}
            <div className="flex items-center justify-between mb-8">
              <Button
                variant="outline"
                onClick={handlePreviousSection}
                disabled={currentSection === 0}
              >
                Previous Section
              </Button>

              <div className="flex items-center gap-2">
                {module.content.sections.map((_, index) => (
                  <div
                    key={index}
                    className={`w-3 h-3 rounded-full ${
                      index === currentSection
                        ? 'bg-blue-500'
                        : readingTime[index] && hasMetMinimumTime(readingTime[index].spent, readingTime[index].required)
                          ? 'bg-green-500'
                          : 'bg-slate-200'
                    }`}
                  />
                ))}
              </div>

              {currentSection < module.content.sections.length - 1 ? (
                <Button onClick={handleNextSection}>
                  Next Section
                  <ArrowRight className="w-4 h-4 ml-2" />
                </Button>
              ) : (
                <Button
                  onClick={() => setShowQuiz(true)}
                  disabled={!canTakeQuiz}
                  className={canTakeQuiz ? 'bg-green-600 hover:bg-green-700' : ''}
                >
                  {canTakeQuiz ? 'Take Quiz' : 'Complete Requirements'}
                  <ArrowRight className="w-4 h-4 ml-2" />
                </Button>
              )}
            </div>
          </TabsContent>

          <TabsContent value="videos" className="mt-6">
            <div className="space-y-6">
              {moduleVideos.length > 0 ? (
                moduleVideos.map((video) => (
                  <VideoPlayer
                    key={video.id}
                    videoId={video.id}
                    title={video.title}
                    duration={video.duration}
                    onTimeUpdate={handleVideoTimeUpdate}
                    onComplete={handleVideoComplete}
                    isCompleted={videoProgress[video.id]?.completed || false}
                  />
                ))
              ) : (
                <Card className="p-8 text-center">
                  <p className="text-slate-600">No videos available for this module.</p>
                </Card>
              )}
            </div>
          </TabsContent>

          <TabsContent value="charts" className="mt-6">
            <div className="space-y-6">
              {moduleCharts.length > 0 ? (
                moduleCharts.map((chart) => (
                  <InteractiveChart
                    key={chart.id}
                    chartId={chart.id}
                    title={chart.title}
                    data={chart.data || []}
                    minViewTime={chart.minViewTime}
                    onTimeComplete={handleChartTimeComplete}
                    isCompleted={chartProgress[chart.id]?.completed || false}
                  />
                ))
              ) : (
                <Card className="p-8 text-center">
                  <p className="text-slate-600">No interactive charts available for this module.</p>
                </Card>
              )}
            </div>
          </TabsContent>
        </Tabs>

        {/* IPIRP Compliance Notice */}
        <Card className="bg-gradient-to-r from-amber-50 to-yellow-50 border-amber-200">
          <CardContent className="p-6">
            <h3 className="font-semibold text-amber-800 mb-2">NYS IPIRP Compliance Requirements</h3>
            <p className="text-sm text-amber-700">
              This module meets New York State Internet Point and Insurance Reduction Program requirements. 
              You must complete all reading content (with minimum time requirements), watch all educational videos, 
              and review all interactive charts before the quiz becomes available. Reading time is calculated 
              based on a standard 225 words per minute reading speed as specified by NYS DMV educational standards.
            </p>
          </CardContent>
        </Card>
      </div>
    </div>
  );
};

export default ModuleContent;