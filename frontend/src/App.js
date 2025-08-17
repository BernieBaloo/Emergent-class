import React, { useState, useEffect } from 'react';
import './App.css';
import Sidebar from './components/Sidebar';
import ModuleContent from './components/ModuleContent';
import Quiz from './components/Quiz';
import ComplianceInfo from './components/ComplianceInfo';
import Certificate from './components/Certificate';
import { courseModules, finalExam, courseRequirements } from './mock/courseData';
import { Toaster } from './components/ui/toaster';
import { useToast } from './hooks/use-toast';

function App() {
  const [modules, setModules] = useState([]);
  const [currentModule, setCurrentModule] = useState(1);
  const [showFinalExam, setShowFinalExam] = useState(false);
  const [showCompliance, setShowCompliance] = useState(false);
  const [courseCompleted, setCourseCompleted] = useState(false);
  const [studentName, setStudentName] = useState('');
  const { toast } = useToast();

  // Load data from localStorage on component mount
  useEffect(() => {
    const savedModules = localStorage.getItem('defensiveDrivingModules');
    const savedCurrentModule = localStorage.getItem('currentModule');
    const savedCourseCompleted = localStorage.getItem('courseCompleted');
    const savedStudentName = localStorage.getItem('studentName');

    if (savedModules) {
      setModules(JSON.parse(savedModules));
    } else {
      setModules(courseModules);
    }

    if (savedCurrentModule) {
      setCurrentModule(JSON.parse(savedCurrentModule));
    }

    if (savedCourseCompleted) {
      setCourseCompleted(JSON.parse(savedCourseCompleted));
    }

    if (savedStudentName) {
      setStudentName(savedStudentName);
    }
  }, []);

  // Save to localStorage whenever modules change
  useEffect(() => {
    if (modules.length > 0) {
      localStorage.setItem('defensiveDrivingModules', JSON.stringify(modules));
    }
  }, [modules]);

  useEffect(() => {
    localStorage.setItem('currentModule', JSON.stringify(currentModule));
  }, [currentModule]);

  useEffect(() => {
    localStorage.setItem('courseCompleted', JSON.stringify(courseCompleted));
  }, [courseCompleted]);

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

  const handleModuleComplete = (moduleId) => {
    setModules(prevModules => 
      prevModules.map(module => 
        module.id === moduleId 
          ? { ...module, completed: true }
          : module
      )
    );

    toast({
      title: "Module Completed!",
      description: `You've successfully completed Module ${moduleId}. Great job!`,
    });

    // Check if all modules are completed
    const updatedModules = modules.map(module => 
      module.id === moduleId ? { ...module, completed: true } : module
    );
    
    if (updatedModules.every(module => module.completed)) {
      toast({
        title: "All Modules Complete!",
        description: "You can now take the final assessment to get your certificate.",
      });
    }
  };

  const handleTimeUpdate = (moduleId, timeSpent) => {
    setModules(prevModules =>
      prevModules.map(module =>
        module.id === moduleId
          ? { ...module, timeSpent }
          : module
      )
    );
  };

  const handleFinalExamComplete = (passed) => {
    if (passed) {
      setCourseCompleted(true);
      // Get student name for certificate
      const name = prompt("Please enter your name for the certificate:") || "Course Participant";
      setStudentName(name);
      localStorage.setItem('studentName', name);
      
      toast({
        title: "Congratulations! 🎉",
        description: "You've successfully completed the NYS PIRP Course and earned your certificate!",
      });
    } else {
      toast({
        title: "Please Try Again",
        description: "You need 80% to pass the final assessment. Review the material and retake the exam.",
        variant: "destructive"
      });
    }
  };

  const calculateProgress = () => {
    if (modules.length === 0) return 0;
    const completedModules = modules.filter(module => module.completed).length;
    return (completedModules / modules.length) * 100;
  };

  const getTotalTimeSpent = () => {
    return modules.reduce((acc, module) => acc + module.timeSpent, 0);
  };

  const meetsTimeRequirement = () => {
    return getTotalTimeSpent() >= courseRequirements.minimumTime;
  };

  const handleDownloadCertificate = () => {
    // In a real app, this would generate and download a PDF certificate
    toast({
      title: "Certificate Downloaded",
      description: "Your PIRP certificate has been saved to your downloads folder.",
    });
  };

  const handleNewCourse = () => {
    // Reset course data for a new student
    if (confirm("Are you sure you want to start a new course? This will reset all progress.")) {
      localStorage.clear();
      setModules(courseModules);
      setCurrentModule(1);
      setCourseCompleted(false);
      setStudentName('');
      setShowFinalExam(false);
      setShowCompliance(false);
      toast({
        title: "Course Reset",
        description: "Starting fresh course for new student.",
      });
    }
  };

  const allModulesCompleted = modules.every(module => module.completed);
  const currentModuleData = modules.find(module => module.id === currentModule);

  // Show certificate if course is completed
  if (courseCompleted) {
    return (
      <div className="min-h-screen bg-slate-100">
        <Certificate
          studentName={studentName}
          completionDate={new Date()}
          courseHours="5.5"
          onDownload={handleDownloadCertificate}
          onNewCourse={handleNewCourse}
        />
        <Toaster />
      </div>
    );
  }

  return (
    <div className="flex h-screen bg-slate-100">
      <Sidebar
        modules={modules}
        currentModule={currentModule}
        onModuleSelect={handleModuleSelect}
        progress={calculateProgress()}
        finalExamUnlocked={allModulesCompleted && meetsTimeRequirement()}
      />
      
      <div className="flex-1 flex flex-col">
        {showCompliance ? (
          <div className="flex-1 overflow-y-auto bg-white">
            <ComplianceInfo />
          </div>
        ) : showFinalExam ? (
          <Quiz
            questions={finalExam.questions}
            moduleTitle="Final Assessment - PIRP"
            onComplete={handleFinalExamComplete}
            onBack={() => setShowFinalExam(false)}
            isFinalExam={true}
          />
        ) : currentModuleData ? (
          <ModuleContent
            module={currentModuleData}
            onComplete={handleModuleComplete}
            onTimeUpdate={handleTimeUpdate}
            isCompleted={currentModuleData.completed}
          />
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
  );
}

export default App;