import React, { useState, useEffect, useRef } from 'react';
import { Play, Pause, Volume2, VolumeX, RotateCcw } from 'lucide-react';
import { Card, CardContent } from './ui/card';
import { Button } from './ui/button';
import { Progress } from './ui/progress';

const VideoPlayer = ({ 
  videoId, 
  title, 
  duration, 
  onTimeUpdate, 
  onComplete, 
  isCompleted = false,
  autoStart = false 
}) => {
  const [isPlaying, setIsPlaying] = useState(false);
  const [currentTime, setCurrentTime] = useState(0);
  const [isMuted, setIsMuted] = useState(false);
  const [hasStarted, setHasStarted] = useState(false);
  const videoRef = useRef(null);
  const intervalRef = useRef(null);

  // Simulate video playback (since we don't have actual video files)
  useEffect(() => {
    if (isPlaying && !isCompleted) {
      intervalRef.current = setInterval(() => {
        setCurrentTime(prev => {
          const newTime = prev + 1;
          if (newTime >= duration) {
            setIsPlaying(false);
            onComplete(videoId);
            return duration;
          }
          onTimeUpdate(videoId, newTime);
          return newTime;
        });
      }, 1000);
    } else {
      if (intervalRef.current) {
        clearInterval(intervalRef.current);
      }
    }

    return () => {
      if (intervalRef.current) {
        clearInterval(intervalRef.current);
      }
    };
  }, [isPlaying, isCompleted, duration, videoId, onTimeUpdate, onComplete]);

  // Auto-start if specified
  useEffect(() => {
    if (autoStart && !hasStarted && !isCompleted) {
      handlePlay();
    }
  }, [autoStart, hasStarted, isCompleted]);

  const handlePlay = () => {
    if (!isCompleted && currentTime < duration) {
      setIsPlaying(true);
      setHasStarted(true);
    }
  };

  const handlePause = () => {
    setIsPlaying(false);
  };

  const handleRestart = () => {
    setCurrentTime(0);
    setIsPlaying(false);
    setHasStarted(false);
    onTimeUpdate(videoId, 0);
  };

  const formatTime = (seconds) => {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins}:${secs.toString().padStart(2, '0')}`;
  };

  const progress = (currentTime / duration) * 100;

  return (
    <Card className="w-full max-w-2xl mx-auto">
      <CardContent className="p-0">
        {/* Video Display Area */}
        <div className="relative bg-slate-900 aspect-video rounded-t-lg overflow-hidden">
          {/* Simulated video content */}
          <div className="absolute inset-0 bg-gradient-to-br from-blue-900 to-slate-800 flex items-center justify-center">
            <div className="text-center text-white p-8">
              <h3 className="text-2xl font-bold mb-4">{title}</h3>
              {isCompleted ? (
                <div className="text-green-400 text-lg">✓ Video Completed</div>
              ) : isPlaying ? (
                <div className="text-blue-400 text-lg animate-pulse">Playing...</div>
              ) : (
                <div className="text-slate-400">Click play to start</div>
              )}
              <div className="mt-4 text-sm text-slate-300">
                Educational Content - NYS DMV Approved
              </div>
            </div>
          </div>

          {/* Play/Pause Overlay */}
          {!isPlaying && !isCompleted && (
            <div className="absolute inset-0 flex items-center justify-center bg-black bg-opacity-50">
              <Button
                onClick={handlePlay}
                size="lg"
                className="rounded-full w-16 h-16 p-0 bg-white/20 backdrop-blur-sm hover:bg-white/30"
              >
                <Play className="w-8 h-8 text-white" />
              </Button>
            </div>
          )}
        </div>

        {/* Video Controls */}
        <div className="p-4 space-y-4">
          {/* Progress Bar */}
          <div className="space-y-2">
            <Progress value={progress} className="h-2" />
            <div className="flex justify-between text-sm text-slate-600">
              <span>{formatTime(currentTime)}</span>
              <span>{formatTime(duration)}</span>
            </div>
          </div>

          {/* Control Buttons */}
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-2">
              {isCompleted ? (
                <Button onClick={handleRestart} variant="outline" size="sm">
                  <RotateCcw className="w-4 h-4 mr-2" />
                  Restart
                </Button>
              ) : (
                <>
                  {isPlaying ? (
                    <Button onClick={handlePause} variant="outline" size="sm">
                      <Pause className="w-4 h-4 mr-2" />
                      Pause
                    </Button>
                  ) : (
                    <Button onClick={handlePlay} size="sm" disabled={currentTime >= duration}>
                      <Play className="w-4 h-4 mr-2" />
                      {hasStarted ? 'Resume' : 'Play'}
                    </Button>
                  )}
                </>
              )}

              <Button
                onClick={() => setIsMuted(!isMuted)}
                variant="ghost"
                size="sm"
              >
                {isMuted ? (
                  <VolumeX className="w-4 h-4" />
                ) : (
                  <Volume2 className="w-4 h-4" />
                )}
              </Button>
            </div>

            <div className="text-sm text-slate-600">
              {isCompleted ? (
                <span className="text-green-600 font-medium">✓ Completed</span>
              ) : (
                <span>Required viewing time: {formatTime(duration)}</span>
              )}
            </div>
          </div>

          {/* Video Info */}
          <div className="border-t pt-4">
            <p className="text-sm text-slate-600">
              This video is part of the NYS DMV approved curriculum and must be viewed completely 
              to meet IPIRP requirements. The video cannot be fast-forwarded or skipped.
            </p>
          </div>
        </div>
      </CardContent>
    </Card>
  );
};

export default VideoPlayer;