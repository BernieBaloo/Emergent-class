import { useState, useEffect } from 'react';
import { courseService, progressService } from '../services/api';
import { useToast } from './use-toast';

export const useCourse = () => {
  const [modules, setModules] = useState([]);
  const [finalExam, setFinalExam] = useState(null);
  const [requirements, setRequirements] = useState(null);
  const [progress, setProgress] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const { toast } = useToast();

  // Load course data and user progress
  const loadCourseData = async () => {
    try {
      setLoading(true);
      setError(null);

      // Load course content
      const [modulesData, examData, requirementsData, progressData] = await Promise.all([
        courseService.getModules(),
        courseService.getFinalExam(),
        courseService.getRequirements(),
        progressService.getProgress()
      ]);

      // Merge modules with user progress
      const mergedModules = modulesData.map(module => {
        const userProgress = progressData.modules.find(p => p.moduleId === module.id);
        return {
          ...module,
          timeSpent: userProgress?.timeSpent || 0,
          completed: userProgress?.completed || false,
          lastAccessed: userProgress?.lastAccessed,
          quizScore: userProgress?.quizScore
        };
      });

      setModules(mergedModules);
      setFinalExam(examData);
      setRequirements(requirementsData);
      setProgress(progressData);
    } catch (err) {
      console.error('Failed to load course data:', err);
      setError(err.response?.data?.detail || 'Failed to load course data');
      toast({
        title: "Error Loading Course",
        description: "Failed to load course data. Please refresh the page.",
        variant: "destructive"
      });
    } finally {
      setLoading(false);
    }
  };

  // Update time spent on a module
  const updateTimeSpent = async (moduleId, timeSpent) => {
    try {
      await progressService.updateTimeSpent(moduleId, timeSpent);
      
      // Update local state
      setModules(prevModules =>
        prevModules.map(module =>
          module.id === moduleId
            ? { ...module, timeSpent }
            : module
        )
      );

      // Update total time in progress
      setProgress(prevProgress => ({
        ...prevProgress,
        totalTimeSpent: prevProgress.totalTimeSpent + (timeSpent - modules.find(m => m.id === moduleId)?.timeSpent || 0)
      }));
    } catch (err) {
      console.error('Failed to update time:', err);
      toast({
        title: "Error",
        description: "Failed to update progress. Please try again.",
        variant: "destructive"
      });
    }
  };

  // Submit quiz answers
  const submitQuiz = async (moduleId, answers, timeSpent) => {
    try {
      const result = await progressService.submitQuiz(moduleId, answers, timeSpent);
      
      // Update module completion status
      if (result.passed) {
        setModules(prevModules =>
          prevModules.map(module =>
            module.id === moduleId
              ? { ...module, completed: true, quizScore: result.score, timeSpent }
              : module
          )
        );

        toast({
          title: "Quiz Passed!",
          description: `You scored ${result.score}% and completed the module.`,
        });
      } else {
        toast({
          title: "Quiz Failed",
          description: `You scored ${result.score}%. You need 80% to pass. Please review and try again.`,
          variant: "destructive"
        });
      }

      return result;
    } catch (err) {
      console.error('Failed to submit quiz:', err);
      toast({
        title: "Submission Error",
        description: "Failed to submit quiz. Please try again.",
        variant: "destructive"
      });
      throw err;
    }
  };

  // Submit final exam
  const submitFinalExam = async (answers, timeSpent) => {
    try {
      const result = await progressService.submitFinalExam(answers, timeSpent);
      
      if (result.passed) {
        setProgress(prevProgress => ({
          ...prevProgress,
          courseCompleted: true,
          certificateIssued: !!result.certificateId,
          certificateId: result.certificateId
        }));

        toast({
          title: "Congratulations! 🎉",
          description: result.certificateId 
            ? "You've passed and earned your certificate!"
            : "You've passed the final exam!",
        });
      } else {
        toast({
          title: "Final Exam Failed",
          description: `You scored ${result.score}%. You need 80% to pass. Please review and try again.`,
          variant: "destructive"
        });
      }

      return result;
    } catch (err) {
      console.error('Failed to submit final exam:', err);
      toast({
        title: "Submission Error",
        description: "Failed to submit final exam. Please try again.",
        variant: "destructive"
      });
      throw err;
    }
  };

  // Calculate progress percentage
  const calculateProgress = () => {
    if (modules.length === 0) return 0;
    const completedModules = modules.filter(module => module.completed).length;
    return Math.round((completedModules / modules.length) * 100);
  };

  // Check if final exam is unlocked
  const isFinalExamUnlocked = () => {
    const allModulesCompleted = modules.every(module => module.completed);
    const minimumTimeMet = progress?.totalTimeSpent >= (requirements?.minimumTime || 320);
    return allModulesCompleted && minimumTimeMet;
  };

  // Initialize course data on mount
  useEffect(() => {
    loadCourseData();
  }, []);

  return {
    modules,
    finalExam,
    requirements,
    progress,
    loading,
    error,
    updateTimeSpent,
    submitQuiz,
    submitFinalExam,
    calculateProgress,
    isFinalExamUnlocked,
    refreshCourse: loadCourseData
  };
};