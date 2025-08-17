import React, { useState } from 'react';
import { CheckCircle, XCircle, ArrowLeft, ArrowRight, Award } from 'lucide-react';
import { Button } from './ui/button';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';
import { RadioGroup, RadioGroupItem } from './ui/radio-group';
import { Label } from './ui/label';
import LoadingSpinner from './LoadingSpinner';

const Quiz = ({ questions, moduleTitle, onComplete, onBack, isFinalExam = false, onSubmit }) => {
  const [currentQuestion, setCurrentQuestion] = useState(0);
  const [answers, setAnswers] = useState({});
  const [showResults, setShowResults] = useState(false);
  const [score, setScore] = useState(0);
  const [submitting, setSubmitting] = useState(false);
  const [result, setResult] = useState(null);

  const handleAnswerSelect = (questionId, answerIndex) => {
    setAnswers(prev => ({
      ...prev,
      [questionId]: answerIndex
    }));
  };

  const handleNext = async () => {
    if (currentQuestion < questions.length - 1) {
      setCurrentQuestion(currentQuestion + 1);
    } else {
      await handleSubmitQuiz();
    }
  };

  const handlePrevious = () => {
    if (currentQuestion > 0) {
      setCurrentQuestion(currentQuestion - 1);
    }
  };

  const handleSubmitQuiz = async () => {
    setSubmitting(true);
    
    try {
      // Convert answers to array format expected by API
      const answersArray = questions.map(question => answers[question.id] || 0);
      
      let submissionResult;
      if (onSubmit) {
        // Use provided submission function (for module quizzes and final exam)
        submissionResult = await onSubmit(answersArray);
      } else {
        // Fallback to local calculation (should not happen with API integration)
        let correct = 0;
        questions.forEach(question => {
          if (answers[question.id] === question.correctAnswer) {
            correct++;
          }
        });
        const percentage = Math.round((correct / questions.length) * 100);
        submissionResult = {
          score: percentage,
          passed: percentage >= 80,
          correctAnswers: correct,
          totalQuestions: questions.length
        };
      }

      setResult(submissionResult);
      setScore(submissionResult.score);
      setShowResults(true);
      
      // Call onComplete with result
      if (onComplete) {
        onComplete(submissionResult.passed, submissionResult);
      }
    } catch (error) {
      console.error('Failed to submit quiz:', error);
      // Handle error - could show error message
    } finally {
      setSubmitting(false);
    }
  };

  const getScoreColor = (score) => {
    if (score >= 80) return 'text-green-600';
    if (score >= 70) return 'text-yellow-600';
    return 'text-red-600';
  };

  const getScoreMessage = (score) => {
    if (score >= 80) {
      return isFinalExam 
        ? "Congratulations! You've successfully completed the NY Defensive Driving Course!"
        : "Excellent work! You've passed this module.";
    }
    if (score >= 70) {
      return "Good effort, but you need 80% to pass. Please review the material and try again.";
    }
    return "Please review the course material carefully and retake the quiz.";
  };

  if (submitting) {
    return (
      <div className="flex-1 overflow-y-auto bg-white">
        <div className="max-w-3xl mx-auto p-8">
          <LoadingSpinner text="Submitting your quiz..." />
        </div>
      </div>
    );
  }

  if (showResults && result) {
    const passed = result.passed;
    
    return (
      <div className="flex-1 overflow-y-auto bg-white">
        <div className="max-w-3xl mx-auto p-8">
          <Card className={`border-2 ${passed ? 'border-green-200 bg-gradient-to-r from-green-50 to-emerald-50' : 'border-red-200 bg-gradient-to-r from-red-50 to-pink-50'}`}>
            <CardHeader className="text-center">
              <div className={`mx-auto w-16 h-16 rounded-full flex items-center justify-center mb-4 ${
                passed ? 'bg-green-100' : 'bg-red-100'
              }`}>
                {passed ? (
                  <Award className="w-8 h-8 text-green-600" />
                ) : (
                  <XCircle className="w-8 h-8 text-red-600" />
                )}
              </div>
              <CardTitle className="text-2xl">
                {isFinalExam ? 'Final Assessment Results' : 'Quiz Results'}
              </CardTitle>
            </CardHeader>
            <CardContent className="text-center">
              <div className="mb-6">
                <div className={`text-4xl font-bold mb-2 ${getScoreColor(score)}`}>
                  {score}%
                </div>
                <p className="text-slate-600 mb-4">
                  {result.correctAnswers} out of {questions.length} correct
                </p>
                <p className={`text-lg font-medium ${passed ? 'text-green-700' : 'text-red-700'}`}>
                  {getScoreMessage(score)}
                </p>
              </div>

              {/* Detailed Results */}
              <div className="text-left space-y-4 mb-6">
                <h3 className="font-semibold text-slate-800 mb-3">Review Your Answers:</h3>
                {questions.map((question, index) => {
                  const userAnswer = answers[question.id];
                  const isCorrect = userAnswer === question.correctAnswer;
                  
                  return (
                    <Card key={question.id} className={`border ${isCorrect ? 'border-green-200 bg-green-50' : 'border-red-200 bg-red-50'}`}>
                      <CardContent className="p-4">
                        <div className="flex items-start gap-3">
                          {isCorrect ? (
                            <CheckCircle className="w-5 h-5 text-green-600 mt-1" />
                          ) : (
                            <XCircle className="w-5 h-5 text-red-600 mt-1" />
                          )}
                          <div className="flex-1">
                            <p className="font-medium text-slate-800 mb-2">
                              Q{index + 1}: {question.question}
                            </p>
                            <p className={`text-sm ${isCorrect ? 'text-green-700' : 'text-red-700'}`}>
                              Your answer: {question.options[userAnswer]}
                            </p>
                            {!isCorrect && (
                              <p className="text-sm text-green-700 mt-1">
                                Correct answer: {question.options[question.correctAnswer]}
                              </p>
                            )}
                            {question.explanation && (
                              <p className="text-sm text-slate-600 mt-2 italic">
                                {question.explanation}
                              </p>
                            )}
                          </div>
                        </div>
                      </CardContent>
                    </Card>
                  );
                })}
              </div>

              <div className="space-y-3">
                {passed ? (
                  <Button 
                    onClick={onBack}
                    className="bg-green-600 hover:bg-green-700"
                  >
                    {isFinalExam ? 'View Certificate' : 'Continue Course'}
                    <Award className="w-4 h-4 ml-2" />
                  </Button>
                ) : (
                  <Button 
                    onClick={() => {
                      setShowResults(false);
                      setCurrentQuestion(0);
                      setAnswers({});
                      setResult(null);
                    }}
                    variant="outline"
                  >
                    Retake Quiz
                  </Button>
                )}
                <Button variant="outline" onClick={onBack}>
                  <ArrowLeft className="w-4 h-4 mr-2" />
                  Back to Course
                </Button>
              </div>
            </CardContent>
          </Card>
        </div>
      </div>
    );
  }

  const currentQuestionData = questions[currentQuestion];

  return (
    <div className="flex-1 overflow-y-auto bg-white">
      <div className="max-w-3xl mx-auto p-8">
        {/* Header */}
        <div className="mb-8">
          <Button variant="outline" onClick={onBack} className="mb-4">
            <ArrowLeft className="w-4 h-4 mr-2" />
            Back to {isFinalExam ? 'Course' : 'Module'}
          </Button>
          
          <div className="flex items-center justify-between mb-4">
            <h1 className="text-2xl font-bold text-slate-900">
              {isFinalExam ? 'Final Assessment' : `${moduleTitle} - Quiz`}
            </h1>
            <span className="text-slate-600">
              Question {currentQuestion + 1} of {questions.length}
            </span>
          </div>
          
          <div className="w-full bg-slate-200 rounded-full h-2">
            <div 
              className="bg-blue-500 h-2 rounded-full transition-all duration-300"
              style={{ width: `${((currentQuestion + 1) / questions.length) * 100}%` }}
            />
          </div>
        </div>

        {/* Question */}
        <Card className="mb-8">
          <CardHeader>
            <CardTitle className="text-xl">
              {currentQuestionData.question}
            </CardTitle>
          </CardHeader>
          <CardContent>
            <RadioGroup
              value={answers[currentQuestionData.id]?.toString()}
              onValueChange={(value) => handleAnswerSelect(currentQuestionData.id, parseInt(value))}
            >
              {currentQuestionData.options.map((option, index) => (
                <div key={index} className="flex items-center space-x-3 p-3 rounded-lg hover:bg-slate-50 transition-colors">
                  <RadioGroupItem value={index.toString()} id={`option-${index}`} />
                  <Label htmlFor={`option-${index}`} className="flex-1 cursor-pointer text-slate-700">
                    {option}
                  </Label>
                </div>
              ))}
            </RadioGroup>
          </CardContent>
        </Card>

        {/* Navigation */}
        <div className="flex items-center justify-between">
          <Button
            variant="outline"
            onClick={handlePrevious}
            disabled={currentQuestion === 0}
          >
            <ArrowLeft className="w-4 h-4 mr-2" />
            Previous
          </Button>

          <div className="text-sm text-slate-600">
            {isFinalExam && "Passing score: 80%"}
          </div>

          <Button
            onClick={handleNext}
            disabled={answers[currentQuestionData.id] === undefined}
          >
            {currentQuestion === questions.length - 1 ? 'Submit Quiz' : 'Next'}
            {currentQuestion !== questions.length - 1 && <ArrowRight className="w-4 h-4 ml-2" />}
          </Button>
        </div>
      </div>
    </div>
  );
};

export default Quiz;