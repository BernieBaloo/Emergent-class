import React, { useState, useEffect } from 'react';
import './App.css';
import AuthWrapper from './components/AuthWrapper';
import Sidebar from './components/Sidebar';
import ModuleContent from './components/ModuleContent';
import Quiz from './components/Quiz';
import ComplianceInfo from './components/ComplianceInfo';
import Certificate from './components/Certificate';
import LoadingSpinner from './components/LoadingSpinner';
import ErrorMessage from './components/ErrorMessage';
import { Toaster } from './components/ui/toaster';
import { authService, certificateService } from './services/api';
import { useCourse } from './hooks/useCourse';
import { useToast } from './hooks/use-toast';

function App() {
  const [user, setUser] = useState(null);
  const [currentModule, setCurrentModule] = useState(1);
  const [showFinalExam, setShowFinalExam] = useState(false);
  const [showCompliance, setShowCompliance] = useState(false);
  const [courseCompleted, setCourseCompleted] = useState(false);
  const [certificate, setCertificate] = useState(null);
  const { toast } = useToast();

  const {
    modules,
    finalExam,
    requirements,
    progress,
    loading: courseLoading,
    error: courseError,
    updateTimeSpent,
    submitQuiz,
    submitFinalExam,
    calculateProgress,
    isFinalExamUnlocked,
    refreshCourse
  } = useCourse();

  // Initialize user on app load
  useEffect(() => {
    const currentUser = authService.getCurrentUser();
    if (currentUser && authService.isAuthenticated()) {
      setUser(currentUser);
    }
  }, []);

  // Check for course completion and certificate
  useEffect(() => {
    if (progress?.courseCompleted && progress?.certificateIssued) {
      setCourseCompleted(true);
      
      // Load certificate data
      if (progress.certificateId) {
        loadCertificate();
      }
    }
  }, [progress]);

  const loadCertificate = async () => {
    try {
      const certData = await certificateService.getCertificate();
      setCertificate(certData);
    } catch (err) {
      console.error('Failed to load certificate:', err);
    }
  };

  const handleAuthSuccess = (userData) => {
    setUser(userData);
    toast({
      title: "Welcome!",
      description: "You can now start your defensive driving course.",
    });
    // Trigger course data reload after authentication
    setTimeout(() => {
      refreshCourse();
    }, 200);
  };

  const handleLogout = () => {
    authService.logout();
    setUser(null);
    setCourseCompleted(false);
    setCertificate(null);
  };

  const handleModuleSelect = (moduleId) => {
    if (moduleId === 'final-exam') {
      setShowFinalExam(true);
      setShowCompliance(false);
      setCurrentModule('final-exam');
    } else if (moduleId === 'compliance') {
      setShowCompliance(true);
      setShowFinalExam(false);
      setCurrentModule('compliance');
    } else {
      setShowFinalExam(false);
      setShowCompliance(false);
      setCurrentModule(moduleId);
    }
  };

  const handleModuleComplete = async (moduleId) => {
    // This is handled by the Quiz component through submitQuiz
    // Just show a success message
    toast({
      title: "Module Completed!",
      description: `You've successfully completed Module ${moduleId}. Great job!`,
    });
  };

  const handleFinalExamComplete = async (passed, examResult) => {
    if (passed) {
      setCourseCompleted(true);
      
      if (examResult.certificateId) {
        toast({
          title: "Congratulations! 🎉",
          description: "You've successfully completed the NYS PIRP Course and earned your certificate!",
        });
        await loadCertificate();
      } else {
        toast({
          title: "Exam Passed!",
          description: "You've passed the final exam. Please ensure all requirements are met for certification.",
        });
      }
    }
  };

  const handleDownloadCertificate = async () => {
    if (certificate?.certificateId) {
      try {
        await certificateService.downloadCertificate(certificate.certificateId);
        toast({
          title: "Certificate Downloaded",
          description: "Your PIRP certificate has been saved to your downloads folder.",
        });
      } catch (err) {
        toast({
          title: "Download Failed",
          description: "Failed to download certificate. Please try again.",
          variant: "destructive"
        });
      }
    }
  };

  const handleNewCourse = () => {
    if (confirm("Are you sure you want to start a new course? This will log you out.")) {
      handleLogout();
      toast({
        title: "Logged Out",
        description: "You can register a new student or log in with different credentials.",
      });
    }
  };

  // Show certificate if course is completed
  if (courseCompleted && certificate) {
    return (
      <div className="min-h-screen bg-slate-100">
        <Certificate
          studentName={certificate.studentName}
          completionDate={certificate.completionDate}
          courseHours={certificate.totalCourseTime.toString()}
          onDownload={handleDownloadCertificate}
          onNewCourse={handleNewCourse}
        />
        <Toaster />
      </div>
    );
  }

  return (
    <AuthWrapper user={user} onAuthSuccess={handleAuthSuccess}>
      <div className="flex h-screen bg-slate-100">
        <Sidebar
          modules={modules}
          currentModule={currentModule}
          onModuleSelect={handleModuleSelect}
          progress={calculateProgress()}
          finalExamUnlocked={isFinalExamUnlocked()}
          onLogout={handleLogout}
          user={user}
        />
        
        <div className="flex-1 flex flex-col">
          {courseLoading ? (
            <div className="flex-1 flex items-center justify-center">
              <LoadingSpinner text="Loading course content..." />
            </div>
          ) : courseError ? (
            <div className="flex-1 flex items-center justify-center">
              <ErrorMessage
                title="Failed to Load Course"
                message={courseError}
                onRetry={refreshCourse}
              />
            </div>
          ) : showCompliance ? (
            <div className="flex-1 overflow-y-auto bg-white">
              <ComplianceInfo />
            </div>
          ) : showFinalExam ? (
            <Quiz
              questions={finalExam?.questions || []}
              moduleTitle="Final Assessment - PIRP"
              onComplete={handleFinalExamComplete}
              onBack={() => setShowFinalExam(false)}
              isFinalExam={true}
              onSubmit={submitFinalExam}
            />
          ) : currentModule && modules.length > 0 ? (
            (() => {
              const currentModuleData = modules.find(module => module.id === currentModule);
              return currentModuleData ? (
                <ModuleContent
                  module={currentModuleData}
                  onComplete={handleModuleComplete}
                  onTimeUpdate={updateTimeSpent}
                  onQuizSubmit={submitQuiz}
                  isCompleted={currentModuleData.completed}
                />
              ) : (
                <div className="flex-1 flex items-center justify-center">
                  <ErrorMessage
                    title="Module Not Found"
                    message="The selected module could not be found."
                    showRetry={false}
                  />
                </div>
              );
            })()
          ) : (
            <div className="flex-1 flex items-center justify-center">
              <div className="text-center max-w-2xl mx-auto p-8">
                <h2 className="text-3xl font-bold text-slate-800 mb-4">
                  Welcome to NYS PIRP Defensive Driving Course
                </h2>
                <p className="text-slate-600 mb-6">
                  This New York State approved Point and Insurance Reduction Program (PIRP) course 
                  will help you become a safer driver while reducing points on your license and 
                  lowering your insurance premiums.
                </p>
                <div className="grid md:grid-cols-3 gap-4 text-center">
                  <div className="bg-white p-4 rounded-lg shadow">
                    <div className="text-2xl font-bold text-blue-600 mb-2">4</div>
                    <div className="text-sm text-slate-600">Points Reduced</div>
                  </div>
                  <div className="bg-white p-4 rounded-lg shadow">
                    <div className="text-2xl font-bold text-green-600 mb-2">10%</div>
                    <div className="text-sm text-slate-600">Insurance Discount</div>
                  </div>
                  <div className="bg-white p-4 rounded-lg shadow">
                    <div className="text-2xl font-bold text-purple-600 mb-2">5.5</div>
                    <div className="text-sm text-slate-600">Hours of Content</div>
                  </div>
                </div>
                <p className="text-sm text-slate-500 mt-4">
                  Select a module from the sidebar to begin your course.
                </p>
              </div>
            </div>
          )}
        </div>
        
        <Toaster />
      </div>
    </AuthWrapper>
  );
}

export default App;