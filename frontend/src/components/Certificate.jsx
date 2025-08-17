import React from 'react';
import { Award, Calendar, User, FileCheck, Download, Shield } from 'lucide-react';
import { Card, CardContent } from './ui/card';
import { Button } from './ui/button';

const Certificate = ({ studentName, completionDate, courseHours, onDownload, onNewCourse }) => {
  const formatDate = (date) => {
    return new Date(date).toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'long',
      day: 'numeric'
    });
  };

  return (
    <div className="max-w-4xl mx-auto p-6">
      <div className="text-center mb-8">
        <div className="flex items-center justify-center gap-3 mb-4">
          <Award className="w-8 h-8 text-green-600" />
          <h1 className="text-3xl font-bold text-slate-800">Course Completed Successfully!</h1>
        </div>
        <p className="text-slate-600 max-w-2xl mx-auto">
          Congratulations! You have successfully completed the New York State approved 
          Point and Insurance Reduction Program (PIRP) defensive driving course.
        </p>
      </div>

      {/* Certificate */}
      <Card className="border-4 border-green-200 bg-gradient-to-br from-green-50 via-white to-emerald-50 shadow-2xl mb-8">
        <CardContent className="p-12">
          <div className="text-center space-y-6">
            {/* Header */}
            <div className="border-b-2 border-green-200 pb-6">
              <div className="flex items-center justify-center gap-3 mb-4">
                <Shield className="w-12 h-12 text-green-600" />
                <div>
                  <h2 className="text-2xl font-bold text-slate-800">New York State</h2>
                  <p className="text-lg text-slate-600">Department of Motor Vehicles</p>
                </div>
              </div>
              <h3 className="text-3xl font-bold text-green-700 mb-2">Certificate of Completion</h3>
              <p className="text-lg text-slate-600">Point and Insurance Reduction Program (PIRP)</p>
            </div>

            {/* Main Certificate Content */}
            <div className="space-y-6">
              <p className="text-xl text-slate-700">This certifies that</p>
              
              <div className="border-2 border-dashed border-green-300 p-4 bg-green-50 rounded-lg">
                <p className="text-3xl font-bold text-green-800">{studentName || 'Course Participant'}</p>
              </div>

              <p className="text-lg text-slate-700">
                has successfully completed the New York State approved defensive driving course
                meeting all requirements of the Point and Insurance Reduction Program
              </p>

              <div className="grid md:grid-cols-3 gap-6 my-8">
                <div className="text-center">
                  <Clock className="w-8 h-8 text-green-600 mx-auto mb-2" />
                  <p className="text-sm text-slate-600">Course Duration</p>
                  <p className="font-bold text-slate-800">{courseHours} Hours</p>
                </div>
                <div className="text-center">
                  <Calendar className="w-8 h-8 text-green-600 mx-auto mb-2" />
                  <p className="text-sm text-slate-600">Date Completed</p>
                  <p className="font-bold text-slate-800">{formatDate(completionDate)}</p>
                </div>
                <div className="text-center">
                  <FileCheck className="w-8 h-8 text-green-600 mx-auto mb-2" />
                  <p className="text-sm text-slate-600">Final Score</p>
                  <p className="font-bold text-slate-800">Passed</p>
                </div>
              </div>

              <div className="border-t-2 border-green-200 pt-6">
                <p className="text-sm text-slate-600 mb-2">Certificate ID: PIRP-{Date.now().toString().slice(-8)}</p>
                <p className="text-sm text-slate-600">
                  This certificate validates completion of a NYS DMV approved course and qualifies 
                  the holder for up to 4 points reduction and 10% insurance discount for 3 years.
                </p>
              </div>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Benefits Summary */}
      <div className="grid md:grid-cols-3 gap-6 mb-8">
        <Card className="border-blue-200 bg-gradient-to-br from-blue-50 to-indigo-50">
          <CardContent className="p-6 text-center">
            <div className="w-12 h-12 bg-blue-100 rounded-full flex items-center justify-center mx-auto mb-4">
              <span className="text-2xl font-bold text-blue-600">4</span>
            </div>
            <h3 className="font-bold text-blue-800 mb-2">Points Reduced</h3>
            <p className="text-sm text-slate-600">
              Up to 4 points will be reduced from your driving record for violations 
              within 18 months prior to course completion.
            </p>
          </CardContent>
        </Card>

        <Card className="border-green-200 bg-gradient-to-br from-green-50 to-emerald-50">
          <CardContent className="p-6 text-center">
            <div className="w-12 h-12 bg-green-100 rounded-full flex items-center justify-center mx-auto mb-4">
              <span className="text-2xl font-bold text-green-600">10%</span>
            </div>
            <h3 className="font-bold text-green-800 mb-2">Insurance Discount</h3>
            <p className="text-sm text-slate-600">
              Receive a 10% reduction in your auto insurance liability and collision 
              premiums for three years.
            </p>
          </CardContent>
        </Card>

        <Card className="border-purple-200 bg-gradient-to-br from-purple-50 to-pink-50">
          <CardContent className="p-6 text-center">
            <div className="w-12 h-12 bg-purple-100 rounded-full flex items-center justify-center mx-auto mb-4">
              <Award className="w-6 h-6 text-purple-600" />
            </div>
            <h3 className="font-bold text-purple-800 mb-2">Immediate Effect</h3>
            <p className="text-sm text-slate-600">
              Benefits take effect immediately upon course completion. 
              Contact your insurance company to apply the discount.
            </p>
          </CardContent>
        </Card>
      </div>

      {/* Action Buttons */}
      <div className="flex flex-col sm:flex-row gap-4 justify-center">
        <Button 
          onClick={onDownload}
          className="bg-green-600 hover:bg-green-700 text-white px-8 py-3"
        >
          <Download className="w-5 h-5 mr-2" />
          Download Certificate
        </Button>
        <Button 
          onClick={onNewCourse}
          variant="outline"
          className="px-8 py-3"
        >
          Take Another Course
        </Button>
      </div>

      {/* Important Information */}
      <Card className="mt-8 border-amber-200 bg-gradient-to-br from-amber-50 to-yellow-50">
        <CardContent className="p-6">
          <h3 className="font-bold text-amber-800 mb-4 flex items-center gap-2">
            <FileCheck className="w-5 h-5" />
            Important Information
          </h3>
          <div className="space-y-3 text-sm text-slate-700">
            <p>
              <strong>Insurance Discount:</strong> Contact your insurance company to apply the 10% discount. 
              You may need to provide this certificate as proof of completion.
            </p>
            <p>
              <strong>Point Reduction:</strong> Points will be automatically reduced from your driving record 
              by the NYS DMV. This may take 1-2 weeks to process.
            </p>
            <p>
              <strong>Course Frequency:</strong> You may take a defensive driving course once every 
              18 months for point reduction and once every 3 years for insurance discounts.
            </p>
            <p>
              <strong>Record Keeping:</strong> Keep this certificate for your records. You may need it 
              when applying for insurance discounts or for verification purposes.
            </p>
          </div>
        </CardContent>
      </Card>
    </div>
  );
};

export default Certificate;