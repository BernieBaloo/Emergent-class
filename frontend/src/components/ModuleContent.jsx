import React, { useState, useEffect } from 'react';
import { Clock, CheckCircle, ArrowRight, Book } from 'lucide-react';
import { Button } from './ui/button';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';
import { Progress } from './ui/progress';
import Quiz from './Quiz';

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

  useEffect(() => {
    setSessionStartTime(Date.now());
    setCurrentSection(0);
    setShowQuiz(false);
    setTimeSpent(module.timeSpent || 0);
  }, [module.id]);

  useEffect(() => {
    const interval = setInterval(() => {
      const newTimeSpent = Math.floor((Date.now() - sessionStartTime) / 1000 / 60) + (module.timeSpent || 0);
      setTimeSpent(newTimeSpent);
      onTimeUpdate(module.id, newTimeSpent);
    }, 60000); // Update every minute

    return () => clearInterval(interval);
  }, [module.id, sessionStartTime, onTimeUpdate, module.timeSpent]);

  const formatTime = (minutes) => {
    if (minutes < 60) return `${minutes}m`;
    const hours = Math.floor(minutes / 60);
    const mins = minutes % 60;
    return `${hours}h ${mins}m`;
  };

  const canTakeQuiz = timeSpent >= module.duration;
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

  return (
    <div className="flex-1 overflow-y-auto bg-white">
      <div className="max-w-4xl mx-auto p-8">
        {/* Header */}
        <div className="mb-8">
          <div className="flex items-center gap-3 mb-4">
            <Book className="w-6 h-6 text-blue-600" />
            <div>
              <h1 className="text-2xl font-bold text-slate-900">
                Module {module.id}: {module.title}
              </h1>
              <p className="text-slate-600">Required time: {formatTime(module.duration)}</p>
            </div>
          </div>

          {/* Progress Card */}
          <Card className="bg-gradient-to-r from-blue-50 to-indigo-50 border-blue-200">
            <CardContent className="p-6">
              <div className="flex items-center justify-between mb-4">
                <div className="flex items-center gap-2">
                  <Clock className="w-5 h-5 text-blue-600" />
                  <span className="font-medium text-slate-800">
                    Time Progress: {formatTime(timeSpent)} / {formatTime(module.duration)}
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
              <p className="text-sm text-slate-600 mt-2">
                {canTakeQuiz 
                  ? "✓ Minimum time requirement met - Quiz available" 
                  : `${module.duration - timeSpent} minutes remaining to unlock quiz`
                }
              </p>
            </CardContent>
          </Card>
        </div>

        {/* Content */}
        <Card className="mb-8">
          <CardHeader>
            <CardTitle className="flex items-center justify-between">
              <span>{currentSectionData.title}</span>
              <span className="text-sm font-normal text-slate-500">
                Section {currentSection + 1} of {module.content.sections.length}
              </span>
            </CardTitle>
          </CardHeader>
          <CardContent className="p-6">
            <div className="prose max-w-none">
              <p className="text-slate-700 leading-relaxed text-lg">
                {currentSectionData.content}
              </p>
            </div>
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
                    : index < currentSection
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
              {canTakeQuiz ? 'Take Quiz' : `Wait ${module.duration - timeSpent}m`}
              <ArrowRight className="w-4 h-4 ml-2" />
            </Button>
          )}
        </div>

        {/* Quiz Status */}
        {!isCompleted && canTakeQuiz && (
          <Card className="bg-gradient-to-r from-green-50 to-emerald-50 border-green-200">
            <CardContent className="p-4">
              <div className="flex items-center gap-3">
                <CheckCircle className="w-5 h-5 text-green-600" />
                <div>
                  <p className="font-medium text-green-900">Ready for Assessment</p>
                  <p className="text-sm text-green-700">
                    You've completed the required study time. Take the quiz to complete this module.
                  </p>
                </div>
              </div>
            </CardContent>
          </Card>
        )}
      </div>
    </div>
  );
};

export default ModuleContent;