import React from 'react';
import { BookOpen, Clock, CheckCircle, Award, LogOut, User } from 'lucide-react';
import { Card } from './ui/card';
import { Progress } from './ui/progress';
import { Button } from './ui/button';

const Sidebar = ({ modules, currentModule, onModuleSelect, progress, finalExamUnlocked, onLogout, user }) => {
  const formatTime = (minutes) => {
    if (minutes < 60) return `${minutes}m`;
    const hours = Math.floor(minutes / 60);
    const mins = minutes % 60;
    return `${hours}h ${mins}m`;
  };

  const getTotalTimeSpent = () => {
    return modules.reduce((acc, module) => acc + (module.timeSpent || 0), 0);
  };

  return (
    <div className="w-72 bg-slate-50 border-r border-slate-200 h-screen overflow-y-auto">
      <div className="p-6">
        <div className="flex items-center gap-3 mb-4">
          <BookOpen className="w-8 h-8 text-blue-600" />
          <div>
            <h1 className="text-xl font-bold text-slate-800">NY Defensive Driving</h1>
            <p className="text-sm text-slate-600">State Approved Course</p>
          </div>
        </div>

        {/* User Info */}
        {user && (
          <Card className="p-3 mb-4 bg-gradient-to-r from-slate-50 to-gray-50 border-slate-200">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <User className="w-4 h-4 text-slate-600" />
                <span className="text-sm font-medium text-slate-700">
                  {user.firstName} {user.lastName}
                </span>
              </div>
              <Button
                variant="ghost"
                size="sm"
                onClick={onLogout}
                className="h-6 px-2 text-slate-500 hover:text-slate-700"
              >
                <LogOut className="w-3 h-3" />
              </Button>
            </div>
          </Card>
        )}

        <Card className="p-4 mb-6 bg-gradient-to-r from-blue-50 to-indigo-50 border-blue-200">
          <div className="flex items-center justify-between mb-2">
            <span className="text-sm font-medium text-slate-700">Course Progress</span>
            <span className="text-sm text-slate-600">{Math.round(progress)}%</span>
          </div>
          <Progress value={progress} className="h-2" />
          <p className="text-xs text-slate-600 mt-2">
            {modules.filter(m => m.completed).length} of {modules.length} modules completed
          </p>
          <div className="mt-3 pt-2 border-t border-blue-200">
            <div className="flex items-center justify-between text-xs text-slate-600">
              <span>Total Time:</span>
              <span>{formatTime(getTotalTimeSpent())} / 5h 20m</span>
            </div>
            <div className="text-xs text-green-600 mt-1">
              ✓ NYS DMV PIRP Approved
            </div>
          </div>
        </Card>

        <div className="space-y-2">
          <h2 className="text-sm font-semibold text-slate-700 uppercase tracking-wide mb-3">
            Course Modules
          </h2>
          
          {modules.map((module) => (
            <button
              key={module.id}
              onClick={() => onModuleSelect(module.id)}
              className={`w-full text-left p-3 rounded-lg transition-all duration-200 hover:bg-white hover:shadow-sm ${
                currentModule === module.id
                  ? 'bg-white shadow-sm border-l-4 border-blue-500'
                  : 'hover:bg-white'
              }`}
            >
              <div className="flex items-start gap-3">
                <div className={`mt-1 ${
                  module.completed 
                    ? 'text-green-500' 
                    : currentModule === module.id 
                      ? 'text-blue-500' 
                      : 'text-slate-400'
                }`}>
                  {module.completed ? (
                    <CheckCircle className="w-5 h-5" />
                  ) : (
                    <BookOpen className="w-5 h-5" />
                  )}
                </div>
                
                <div className="flex-1 min-w-0">
                  <h3 className={`text-sm font-medium ${
                    currentModule === module.id ? 'text-blue-900' : 'text-slate-800'
                  }`}>
                    Module {module.id}: {module.title}
                  </h3>
                  
                  <div className="flex items-center gap-2 mt-1">
                    <Clock className="w-3 h-3 text-slate-500" />
                    <span className="text-xs text-slate-600">
                      {formatTime(module.timeSpent || 0)} / {formatTime(module.duration)}
                    </span>
                  </div>
                  
                  {(module.timeSpent || 0) > 0 && (
                    <div className="mt-2">
                      <Progress 
                        value={((module.timeSpent || 0) / module.duration) * 100} 
                        className="h-1"
                      />
                    </div>
                  )}
                </div>
              </div>
            </button>
          ))}

          <div className="pt-4 border-t border-slate-200 mt-4">
            <button
              onClick={() => onModuleSelect('compliance')}
              className={`w-full text-left p-3 rounded-lg transition-all duration-200 mb-2 ${
                currentModule === 'compliance'
                  ? 'bg-white shadow-sm border-l-4 border-purple-500'
                  : 'hover:bg-white hover:shadow-sm bg-gradient-to-r from-purple-50 to-pink-50 border border-purple-200'
              }`}
            >
              <div className="flex items-start gap-3">
                <BookOpen className={`w-5 h-5 mt-1 ${
                  currentModule === 'compliance' ? 'text-purple-600' : 'text-purple-500'
                }`} />
                <div className="flex-1">
                  <h3 className={`text-sm font-medium ${
                    currentModule === 'compliance' ? 'text-purple-900' : 'text-purple-800'
                  }`}>
                    Course Information
                  </h3>
                  <p className="text-xs text-slate-600 mt-1">
                    NYS DMV requirements & benefits
                  </p>
                </div>
              </div>
            </button>

            <button
              onClick={() => onModuleSelect('final-exam')}
              disabled={!finalExamUnlocked}
              className={`w-full text-left p-3 rounded-lg transition-all duration-200 ${
                finalExamUnlocked
                  ? 'hover:bg-white hover:shadow-sm bg-gradient-to-r from-emerald-50 to-teal-50 border border-emerald-200'
                  : 'opacity-50 cursor-not-allowed bg-slate-100'
              } ${currentModule === 'final-exam' ? 'shadow-sm border-l-4 border-emerald-500' : ''}`}
            >
              <div className="flex items-start gap-3">
                <Award className={`w-5 h-5 mt-1 ${
                  finalExamUnlocked ? 'text-emerald-600' : 'text-slate-400'
                }`} />
                <div className="flex-1">
                  <h3 className={`text-sm font-medium ${
                    finalExamUnlocked ? 'text-emerald-900' : 'text-slate-500'
                  }`}>
                    Final Assessment
                  </h3>
                  <p className="text-xs text-slate-600 mt-1">
                    {finalExamUnlocked ? '15 questions - 80% to pass' : 'Complete all modules first'}
                  </p>
                </div>
              </div>
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Sidebar;