import React from 'react';
import { Shield, Clock, Award, DollarSign, FileCheck } from 'lucide-react';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';
import { Badge } from './ui/badge';

const ComplianceInfo = () => {
  return (
    <div className="max-w-4xl mx-auto p-6">
      <div className="text-center mb-8">
        <div className="flex items-center justify-center gap-3 mb-4">
          <Shield className="w-8 h-8 text-blue-600" />
          <h1 className="text-3xl font-bold text-slate-800">NYS DMV Approved Course</h1>
        </div>
        <Badge variant="outline" className="text-sm px-4 py-2 bg-green-50 text-green-700 border-green-200">
          Point and Insurance Reduction Program (PIRP) Certified
        </Badge>
        <p className="text-slate-600 mt-4 max-w-2xl mx-auto">
          This course meets all New York State Department of Motor Vehicles requirements for 
          defensive driving education and qualifies for point reduction and insurance discounts.
        </p>
      </div>

      <div className="grid md:grid-cols-2 gap-6 mb-8">
        <Card className="border-blue-200 bg-gradient-to-br from-blue-50 to-indigo-50">
          <CardHeader>
            <CardTitle className="flex items-center gap-2 text-blue-800">
              <Clock className="w-5 h-5" />
              Course Requirements
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-3">
            <div className="flex justify-between">
              <span className="text-slate-600">Minimum Time:</span>
              <span className="font-semibold">5 hours 20 minutes</span>
            </div>
            <div className="flex justify-between">
              <span className="text-slate-600">Total Modules:</span>
              <span className="font-semibold">8 Required Modules</span>
            </div>
            <div className="flex justify-between">
              <span className="text-slate-600">Passing Score:</span>
              <span className="font-semibold">80% or Higher</span>
            </div>
            <div className="flex justify-between">
              <span className="text-slate-600">Assessment:</span>
              <span className="font-semibold">15 Question Final Exam</span>
            </div>
          </CardContent>
        </Card>

        <Card className="border-green-200 bg-gradient-to-br from-green-50 to-emerald-50">
          <CardHeader>
            <CardTitle className="flex items-center gap-2 text-green-800">
              <Award className="w-5 h-5" />
              Benefits Upon Completion
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-3">
            <div className="flex justify-between">
              <span className="text-slate-600">Point Reduction:</span>
              <span className="font-semibold">Up to 4 Points</span>
            </div>
            <div className="flex justify-between">
              <span className="text-slate-600">Insurance Discount:</span>
              <span className="font-semibold">10% for 3 Years</span>
            </div>
            <div className="flex justify-between">
              <span className="text-slate-600">Certificate:</span>
              <span className="font-semibold">NYS DMV Recognized</span>
            </div>
            <div className="flex justify-between">
              <span className="text-slate-600">Validity:</span>
              <span className="font-semibold">Immediate</span>
            </div>
          </CardContent>
        </Card>
      </div>

      <Card className="border-purple-200 bg-gradient-to-br from-purple-50 to-pink-50 mb-8">
        <CardHeader>
          <CardTitle className="flex items-center gap-2 text-purple-800">
            <FileCheck className="w-5 h-5" />
            NYS DMV Curriculum Compliance
          </CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-slate-700 mb-4">
            This course covers all topics required by the New York State Department of Motor Vehicles 
            for Point and Insurance Reduction Program (PIRP) certification:
          </p>
          <div className="grid md:grid-cols-2 gap-3">
            <div className="space-y-2">
              <div className="flex items-center gap-2">
                <div className="w-2 h-2 bg-purple-500 rounded-full"></div>
                <span className="text-sm text-slate-700">Traffic Crash Problems & Statistics</span>
              </div>
              <div className="flex items-center gap-2">
                <div className="w-2 h-2 bg-purple-500 rounded-full"></div>
                <span className="text-sm text-slate-700">DWI Laws & Hazardous Acts</span>
              </div>
              <div className="flex items-center gap-2">
                <div className="w-2 h-2 bg-purple-500 rounded-full"></div>
                <span className="text-sm text-slate-700">Aggressive Driving & Road Rage</span>
              </div>
              <div className="flex items-center gap-2">
                <div className="w-2 h-2 bg-purple-500 rounded-full"></div>
                <span className="text-sm text-slate-700">Psychological Factors & Distractions</span>
              </div>
            </div>
            <div className="space-y-2">
              <div className="flex items-center gap-2">
                <div className="w-2 h-2 bg-purple-500 rounded-full"></div>
                <span className="text-sm text-slate-700">Crash Dynamics & Safety Equipment</span>
              </div>
              <div className="flex items-center gap-2">
                <div className="w-2 h-2 bg-purple-500 rounded-full"></div>
                <span className="text-sm text-slate-700">Defensive Driving Techniques</span>
              </div>
              <div className="flex items-center gap-2">
                <div className="w-2 h-2 bg-purple-500 rounded-full"></div>
                <span className="text-sm text-slate-700">Vehicle Emergencies & Road Sharing</span>
              </div>
              <div className="flex items-center gap-2">
                <div className="w-2 h-2 bg-purple-500 rounded-full"></div>
                <span className="text-sm text-slate-700">NY Traffic Laws & Regulations</span>
              </div>
            </div>
          </div>
        </CardContent>
      </Card>

      <Card className="border-amber-200 bg-gradient-to-br from-amber-50 to-yellow-50">
        <CardHeader>
          <CardTitle className="flex items-center gap-2 text-amber-800">
            <DollarSign className="w-5 h-5" />
            Financial Benefits
          </CardTitle>
        </CardHeader>
        <CardContent>
          <div className="text-center">
            <div className="text-3xl font-bold text-amber-700 mb-2">Save Hundreds of Dollars</div>
            <p className="text-slate-700 mb-4">
              The 10% insurance discount can save you $200-500+ annually on your auto insurance premiums, 
              far exceeding the cost of this course.
            </p>
            <div className="grid grid-cols-3 gap-4 text-center">
              <div>
                <div className="text-2xl font-bold text-amber-600">4</div>
                <div className="text-sm text-slate-600">Points Reduced</div>
              </div>
              <div>
                <div className="text-2xl font-bold text-amber-600">10%</div>
                <div className="text-sm text-slate-600">Insurance Discount</div>
              </div>
              <div>
                <div className="text-2xl font-bold text-amber-600">3</div>
                <div className="text-sm text-slate-600">Years of Savings</div>
              </div>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  );
};

export default ComplianceInfo;