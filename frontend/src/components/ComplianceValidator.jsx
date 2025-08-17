import React from 'react';
import { CheckCircle, XCircle, Clock, AlertCircle, BookOpen } from 'lucide-react';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';
import { Progress } from './ui/progress';
import { Badge } from './ui/badge';

const ComplianceValidator = ({ modules, progress, requirements }) => {
  // Calculate compliance metrics
  const totalTimeSpent = modules.reduce((acc, module) => acc + (module.timeSpent || 0), 0);
  const completedModules = modules.filter(module => module.completed).length;
  const totalModules = modules.length;
  
  // IPIRP Requirements Check
  const minimumTimeRequired = requirements?.minimumTime || 320; // 5h 20m in minutes
  const minimumTimeMet = totalTimeSpent >= minimumTimeRequired;
  const allModulesCompleted = completedModules === totalModules;
  
  // Calculate detailed time breakdown
  const readingTimeSpent = modules.reduce((acc, module) => acc + (module.readingTime || 0), 0);
  const videoTimeSpent = modules.reduce((acc, module) => acc + (module.videoTime || 0), 0);
  const chartTimeSpent = modules.reduce((acc, module) => acc + (module.chartTime || 0), 0);
  
  const readingTimeRequired = modules.reduce((acc, module) => acc + (module.readingTime || 30), 0);
  const videoTimeRequired = modules.reduce((acc, module) => acc + (module.videoTime || 0), 0);
  const chartTimeRequired = modules.reduce((acc, module) => acc + (module.chartTime || 0), 0);
  
  // Individual component compliance
  const readingCompliant = readingTimeSpent >= readingTimeRequired;
  const videoCompliant = videoTimeRequired === 0 || videoTimeSpent >= videoTimeRequired;
  const chartCompliant = chartTimeRequired === 0 || chartTimeSpent >= chartTimeRequired;
  
  // Overall compliance status
  const fullyCompliant = minimumTimeMet && allModulesCompleted && readingCompliant && videoCompliant && chartCompliant;
  
  const formatTime = (minutes) => {
    const hours = Math.floor(minutes / 60);
    const mins = minutes % 60;
    return hours > 0 ? `${hours}h ${mins}m` : `${mins}m`;
  };

  const getStatusIcon = (isCompliant) => {
    return isCompliant ? (
      <CheckCircle className="w-5 h-5 text-green-600" />
    ) : (
      <XCircle className="w-5 h-5 text-red-600" />
    );
  };

  const getStatusColor = (isCompliant) => {
    return isCompliant ? 'text-green-600' : 'text-red-600';
  };

  return (
    <div className="space-y-6">
      {/* Overall Compliance Status */}
      <Card className={`border-2 ${fullyCompliant ? 'border-green-200 bg-green-50' : 'border-amber-200 bg-amber-50'}`}>
        <CardHeader>
          <CardTitle className="flex items-center gap-3">
            {fullyCompliant ? (
              <CheckCircle className="w-6 h-6 text-green-600" />
            ) : (
              <AlertCircle className="w-6 h-6 text-amber-600" />
            )}
            <span className={fullyCompliant ? 'text-green-800' : 'text-amber-800'}>
              NYS IPIRP Compliance Status
            </span>
            <Badge variant={fullyCompliant ? 'default' : 'secondary'} className={fullyCompliant ? 'bg-green-600' : 'bg-amber-600'}>
              {fullyCompliant ? 'COMPLIANT' : 'IN PROGRESS'}
            </Badge>
          </CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid md:grid-cols-2 gap-6">
            <div className="space-y-4">
              <div>
                <div className="flex justify-between items-center mb-2">
                  <span className="font-medium">Total Course Time</span>
                  <span className={getStatusColor(minimumTimeMet)}>
                    {formatTime(totalTimeSpent)} / {formatTime(minimumTimeRequired)}
                  </span>
                </div>
                <Progress 
                  value={Math.min((totalTimeSpent / minimumTimeRequired) * 100, 100)} 
                  className="h-2"
                />
                <p className="text-sm text-slate-600 mt-1">
                  {minimumTimeMet ? '✓ Minimum time requirement met' : `${formatTime(minimumTimeRequired - totalTimeSpent)} remaining`}
                </p>
              </div>

              <div>
                <div className="flex justify-between items-center mb-2">
                  <span className="font-medium">Module Completion</span>
                  <span className={getStatusColor(allModulesCompleted)}>
                    {completedModules} / {totalModules}
                  </span>
                </div>
                <Progress 
                  value={(completedModules / totalModules) * 100} 
                  className="h-2"
                />
                <p className="text-sm text-slate-600 mt-1">
                  {allModulesCompleted ? '✓ All modules completed' : `${totalModules - completedModules} modules remaining`}
                </p>
              </div>
            </div>

            <div className="space-y-3">
              <h4 className="font-semibold text-slate-800">Component Requirements</h4>
              
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2">
                  {getStatusIcon(readingCompliant)}
                  <span className="text-sm">Reading Content</span>
                </div>
                <span className="text-sm text-slate-600">
                  {formatTime(readingTimeSpent)} / {formatTime(readingTimeRequired)}
                </span>
              </div>

              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2">
                  {getStatusIcon(videoCompliant)}
                  <span className="text-sm">Educational Videos</span>
                </div>
                <span className="text-sm text-slate-600">
                  {formatTime(videoTimeSpent)} / {formatTime(videoTimeRequired)}
                </span>
              </div>

              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2">
                  {getStatusIcon(chartCompliant)}
                  <span className="text-sm">Interactive Charts</span>
                </div>
                <span className="text-sm text-slate-600">
                  {formatTime(chartTimeSpent)} / {formatTime(chartTimeRequired)}
                </span>
              </div>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Detailed Module Compliance */}
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <BookOpen className="w-5 h-5 text-blue-600" />
            Individual Module Compliance
          </CardTitle>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            {modules.map((module) => {
              const moduleTimeRequired = module.duration || 0;
              const moduleTimeSpent = module.timeSpent || 0;
              const moduleTimeMet = moduleTimeSpent >= moduleTimeRequired;
              const moduleCompleted = module.completed;
              const moduleCompliant = moduleTimeMet && moduleCompleted;

              return (
                <div key={module.id} className="border rounded-lg p-4">
                  <div className="flex items-center justify-between mb-3">
                    <div className="flex items-center gap-3">
                      {getStatusIcon(moduleCompliant)}
                      <div>
                        <h4 className="font-medium">Module {module.id}: {module.title}</h4>
                        <p className="text-sm text-slate-600">
                          {moduleCompleted ? 'Completed' : 'In Progress'} • 
                          Time: {formatTime(moduleTimeSpent)} / {formatTime(moduleTimeRequired)}
                        </p>
                      </div>
                    </div>
                    <Badge variant={moduleCompliant ? 'default' : 'secondary'}>
                      {moduleCompliant ? 'Complete' : 'Pending'}
                    </Badge>
                  </div>
                  
                  <Progress 
                    value={Math.min((moduleTimeSpent / moduleTimeRequired) * 100, 100)} 
                    className="h-2"
                  />
                  
                  {/* Module Component Breakdown */}
                  <div className="grid grid-cols-3 gap-4 mt-3 text-xs text-slate-600">
                    <div>
                      Reading: {formatTime(module.readingTime || 30)}
                    </div>
                    <div>
                      Videos: {formatTime(module.videoTime || 0)}
                    </div>
                    <div>
                      Charts: {formatTime(module.chartTime || 0)}
                    </div>
                  </div>
                </div>
              );
            })}
          </div>
        </CardContent>
      </Card>

      {/* NYS DMV Requirements Summary */}
      <Card className="bg-blue-50 border-blue-200">
        <CardHeader>
          <CardTitle className="text-blue-800">NYS DMV IPIRP Requirements Summary</CardTitle>
        </CardHeader>
        <CardContent className="text-sm text-blue-700">
          <div className="grid md:grid-cols-2 gap-4">
            <div>
              <h4 className="font-semibold mb-2">Time Requirements:</h4>
              <ul className="space-y-1">
                <li>• Minimum 320 minutes (5h 20m) total instruction</li>
                <li>• Reading time based on 225 WPM standard</li>
                <li>• All educational videos must be viewed completely</li>
                <li>• Interactive charts require minimum viewing time</li>
              </ul>
            </div>
            <div>
              <h4 className="font-semibold mb-2">Completion Requirements:</h4>
              <ul className="space-y-1">
                <li>• All 8 modules must be completed</li>
                <li>• Pass each module quiz with 70% or higher</li>
                <li>• Pass final exam with 80% or higher</li>
                <li>• Course must be completed within 30 days</li>
              </ul>
            </div>
          </div>
          <div className="mt-4 p-3 bg-blue-100 rounded-lg">
            <p className="text-center text-blue-800 font-medium">
              Upon successful completion, you will receive up to 4 points reduction 
              and qualify for 10% insurance discount for 3 years.
            </p>
          </div>
        </CardContent>
      </Card>
    </div>
  );
};

export default ComplianceValidator;