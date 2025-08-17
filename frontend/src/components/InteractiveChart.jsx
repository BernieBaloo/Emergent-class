import React, { useState } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';
import { Button } from './ui/button';
import { TrendingUp, TrendingDown, BarChart3, PieChart } from 'lucide-react';

const InteractiveChart = ({ 
  chartId, 
  title, 
  data, 
  type = 'bar',
  minViewTime = 30,
  onTimeComplete,
  isCompleted = false 
}) => {
  const [timeViewed, setTimeViewed] = useState(0);
  const [activeSection, setActiveSection] = useState(null);
  const [chartType, setChartType] = useState(type);

  // Start timing when component mounts
  React.useEffect(() => {
    if (!isCompleted) {
      const interval = setInterval(() => {
        setTimeViewed(prev => {
          const newTime = prev + 1;
          if (newTime >= minViewTime) {
            onTimeComplete(chartId);
          }
          return newTime;
        });
      }, 1000);

      return () => clearInterval(interval);
    }
  }, [isCompleted, minViewTime, chartId, onTimeComplete]);

  const renderBarChart = () => {
    const maxValue = Math.max(...data.map(d => d.value));
    
    return (
      <div className="space-y-4">
        <div className="flex items-end justify-around h-48 border-b border-l border-slate-300 p-4">
          {data.map((item, index) => (
            <div
              key={index}
              className="flex flex-col items-center cursor-pointer group"
              onMouseEnter={() => setActiveSection(index)}
              onMouseLeave={() => setActiveSection(null)}
            >
              <div className="relative">
                <div
                  className={`w-12 transition-all duration-300 ${
                    activeSection === index 
                      ? 'bg-blue-600' 
                      : 'bg-blue-400 hover:bg-blue-500'
                  }`}
                  style={{
                    height: `${(item.value / maxValue) * 160}px`,
                    minHeight: '20px'
                  }}
                />
                {activeSection === index && (
                  <div className="absolute -top-8 left-1/2 transform -translate-x-1/2 bg-slate-800 text-white text-xs px-2 py-1 rounded whitespace-nowrap">
                    {item.value}
                  </div>
                )}
              </div>
              <div className="mt-2 text-xs text-center text-slate-600 max-w-16 break-words">
                {item.label}
              </div>
            </div>
          ))}
        </div>
        
        {/* Y-axis labels */}
        <div className="flex justify-between items-center text-xs text-slate-500 px-4">
          <span>0</span>
          <span>{Math.round(maxValue / 2)}</span>
          <span>{maxValue}</span>
        </div>
      </div>
    );
  };

  const renderPieChart = () => {
    const total = data.reduce((sum, item) => sum + item.value, 0);
    let cumulativePercentage = 0;

    return (
      <div className="flex items-center justify-center">
        <div className="relative">
          <svg width="200" height="200" viewBox="0 0 200 200">
            {data.map((item, index) => {
              const percentage = (item.value / total) * 100;
              const startAngle = (cumulativePercentage / 100) * 360;
              const endAngle = ((cumulativePercentage + percentage) / 100) * 360;
              
              const startAngleRad = (startAngle - 90) * (Math.PI / 180);
              const endAngleRad = (endAngle - 90) * (Math.PI / 180);
              
              const largeArcFlag = percentage > 50 ? 1 : 0;
              
              const x1 = 100 + 80 * Math.cos(startAngleRad);
              const y1 = 100 + 80 * Math.sin(startAngleRad);
              const x2 = 100 + 80 * Math.cos(endAngleRad);
              const y2 = 100 + 80 * Math.sin(endAngleRad);
              
              const pathData = [
                `M 100 100`,
                `L ${x1} ${y1}`,
                `A 80 80 0 ${largeArcFlag} 1 ${x2} ${y2}`,
                'Z'
              ].join(' ');

              cumulativePercentage += percentage;

              const colors = ['#3B82F6', '#10B981', '#F59E0B', '#EF4444', '#8B5CF6', '#06B6D4'];
              
              return (
                <path
                  key={index}
                  d={pathData}
                  fill={colors[index % colors.length]}
                  stroke="#fff"
                  strokeWidth="2"
                  className={`cursor-pointer transition-opacity duration-200 ${
                    activeSection === index ? 'opacity-80' : 'hover:opacity-90'
                  }`}
                  onMouseEnter={() => setActiveSection(index)}
                  onMouseLeave={() => setActiveSection(null)}
                />
              );
            })}
          </svg>

          {/* Legend */}
          <div className="mt-4 space-y-2">
            {data.map((item, index) => {
              const percentage = ((item.value / total) * 100).toFixed(1);
              const colors = ['#3B82F6', '#10B981', '#F59E0B', '#EF4444', '#8B5CF6', '#06B6D4'];
              
              return (
                <div
                  key={index}
                  className="flex items-center gap-2 text-sm cursor-pointer"
                  onMouseEnter={() => setActiveSection(index)}
                  onMouseLeave={() => setActiveSection(null)}
                >
                  <div
                    className="w-3 h-3 rounded"
                    style={{ backgroundColor: colors[index % colors.length] }}
                  />
                  <span>{item.label}: {percentage}%</span>
                </div>
              );
            })}
          </div>
        </div>
      </div>
    );
  };

  const progress = Math.min((timeViewed / minViewTime) * 100, 100);

  return (
    <Card className="w-full">
      <CardHeader>
        <div className="flex items-center justify-between">
          <CardTitle className="flex items-center gap-2">
            {chartType === 'bar' ? (
              <BarChart3 className="w-5 h-5 text-blue-600" />
            ) : (
              <PieChart className="w-5 h-5 text-blue-600" />
            )}
            {title}
          </CardTitle>
          <div className="flex gap-2">
            <Button
              variant={chartType === 'bar' ? 'default' : 'outline'}
              size="sm"
              onClick={() => setChartType('bar')}
            >
              <BarChart3 className="w-4 h-4" />
            </Button>
            <Button
              variant={chartType === 'pie' ? 'default' : 'outline'}
              size="sm"
              onClick={() => setChartType('pie')}
            >
              <PieChart className="w-4 h-4" />
            </Button>
          </div>
        </div>
        
        {/* Time Progress */}
        <div className="space-y-2">
          <div className="flex justify-between text-sm text-slate-600">
            <span>Review Progress:</span>
            <span>{timeViewed}s / {minViewTime}s</span>
          </div>
          <div className="w-full bg-slate-200 rounded-full h-2">
            <div
              className={`h-2 rounded-full transition-all duration-300 ${
                progress >= 100 ? 'bg-green-500' : 'bg-blue-500'
              }`}
              style={{ width: `${progress}%` }}
            />
          </div>
          {progress >= 100 && (
            <div className="text-sm text-green-600 font-medium">
              ✓ Required review time completed
            </div>
          )}
        </div>
      </CardHeader>
      
      <CardContent>
        {chartType === 'bar' ? renderBarChart() : renderPieChart()}
        
        {/* Active Data Display */}
        {activeSection !== null && (
          <Card className="mt-4 bg-blue-50 border-blue-200">
            <CardContent className="p-4">
              <div className="text-sm">
                <div className="font-medium text-blue-900">
                  {data[activeSection].label}
                </div>
                <div className="text-blue-700">
                  Value: {data[activeSection].value}
                  {data[activeSection].description && (
                    <div className="mt-1 text-xs">
                      {data[activeSection].description}
                    </div>
                  )}
                </div>
              </div>
            </CardContent>
          </Card>
        )}

        {/* Chart Requirements Notice */}
        <div className="mt-4 p-3 bg-amber-50 border border-amber-200 rounded-lg">
          <p className="text-sm text-amber-800">
            <strong>IPIRP Requirement:</strong> You must review this chart for at least {minViewTime} seconds 
            to meet NYS DMV educational standards. Interactive elements help reinforce learning objectives.
          </p>
        </div>
      </CardContent>
    </Card>
  );
};

export default InteractiveChart;