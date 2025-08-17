# NYS PIRP Defensive Driving Course - Backend Integration Contracts

## API Contracts

### Authentication & User Management
```
POST /api/auth/register
Body: { email, password, firstName, lastName, phone?, dateOfBirth }
Response: { user, token }

POST /api/auth/login  
Body: { email, password }
Response: { user, token }

GET /api/auth/profile
Headers: { Authorization: Bearer <token> }
Response: { user }
```

### Course Management
```
GET /api/courses/modules
Response: { modules: [...] } // Course structure with module info

GET /api/user/progress
Headers: { Authorization: Bearer <token> }
Response: { 
  modules: [{ moduleId, timeSpent, completed, lastAccessed }],
  totalTimeSpent,
  courseCompleted,
  finalExamAttempts: [],
  certificateIssued
}

POST /api/user/progress/time
Headers: { Authorization: Bearer <token> }
Body: { moduleId, timeSpent }
Response: { success }

POST /api/user/progress/complete-module
Headers: { Authorization: Bearer <token> }
Body: { moduleId, quizScore, quizAnswers }
Response: { success, moduleCompleted }
```

### Quiz & Assessment
```
GET /api/courses/quiz/:moduleId
Response: { questions: [...] } // Quiz questions for module

POST /api/user/quiz/submit
Headers: { Authorization: Bearer <token> }
Body: { moduleId, answers, timeSpent }
Response: { score, passed, correctAnswers }

GET /api/courses/final-exam
Response: { questions: [...] } // Final exam questions

POST /api/user/final-exam/submit  
Headers: { Authorization: Bearer <token> }
Body: { answers, timeSpent }
Response: { score, passed, certificateId? }
```

### Certificate Management
```
GET /api/user/certificate
Headers: { Authorization: Bearer <token> }
Response: { certificate: { id, issuedDate, studentName, score } }

GET /api/certificate/download/:certificateId
Response: PDF certificate file

POST /api/certificate/verify
Body: { certificateId }
Response: { valid, studentInfo, completionDate }
```

## Data Models

### User Model
```javascript
{
  _id: ObjectId,
  email: String (unique),
  password: String (hashed),
  firstName: String,
  lastName: String,
  phone: String?,
  dateOfBirth: Date,
  createdAt: Date,
  updatedAt: Date
}
```

### UserProgress Model
```javascript
{
  _id: ObjectId,
  userId: ObjectId (ref: User),
  modules: [{
    moduleId: Number,
    timeSpent: Number, // minutes
    completed: Boolean,
    completedAt: Date?,
    lastAccessed: Date,
    quizScore: Number?,
    quizAnswers: [Number] // array of selected answer indices
  }],
  totalTimeSpent: Number,
  courseStarted: Date,
  courseCompleted: Boolean,
  courseCompletedAt: Date?,
  finalExamAttempts: [{
    attemptDate: Date,
    score: Number,
    passed: Boolean,
    answers: [Number],
    timeSpent: Number
  }],
  certificateIssued: Boolean,
  certificateId: String?
}
```

### Certificate Model
```javascript
{
  _id: ObjectId,
  certificateId: String (unique),
  userId: ObjectId (ref: User),
  studentName: String,
  completionDate: Date,
  finalExamScore: Number,
  totalCourseTime: Number,
  isValid: Boolean,
  createdAt: Date
}
```

### Course Model (Static Data)
```javascript
{
  _id: ObjectId,
  modules: [Module], // Same structure as current courseModules
  finalExam: Object, // Same structure as current finalExam
  requirements: Object // Same as courseRequirements
}
```

## Mock Data to Replace

### Current Frontend Mock Data (mock/courseData.js)
- `courseModules` → Backend API `/api/courses/modules`
- `finalExam` → Backend API `/api/courses/final-exam`  
- `courseRequirements` → Backend API `/api/courses/requirements`

### Current LocalStorage Data
- `defensiveDrivingModules` → User progress in database
- `currentModule` → Session state only
- `courseCompleted` → User progress in database
- `studentName` → User profile data

## Backend Implementation Plan

### Phase 1: Core Models & Auth
1. User authentication with JWT
2. User registration/login endpoints
3. Basic user profile management
4. MongoDB models setup

### Phase 2: Course Data & Progress
1. Course module endpoints (static data)
2. User progress tracking
3. Time tracking endpoints
4. Module completion logic

### Phase 3: Quiz & Assessment
1. Quiz submission endpoints
2. Score calculation and validation
3. Final exam logic
4. Progress validation (time requirements)

### Phase 4: Certificate System
1. Certificate generation upon course completion
2. PDF certificate creation
3. Certificate verification system
4. Download endpoints

## Frontend Integration Changes

### Remove Mock Dependencies
```javascript
// REMOVE: import { courseModules, finalExam } from './mock/courseData';
// REPLACE WITH: API calls to backend endpoints
```

### Add API Service Layer
```javascript
// services/api.js
- authService (login, register, profile)
- courseService (getModules, getFinalExam)
- progressService (updateTime, completeModule, getProgress)
- quizService (submitQuiz, submitFinalExam)
- certificateService (getCertificate, downloadCertificate)
```

### Update State Management
- Replace localStorage with API calls
- Add loading states for all API operations
- Add error handling for network requests
- Implement proper authentication flow

### Authentication Flow
1. Login/Register pages
2. Protected routes for course content
3. JWT token management
4. Session persistence

## Compliance & Security

### NYS DMV Requirements
- Maintain minimum time tracking (5h 20m total)
- Enforce 80% passing score on final exam
- Generate verifiable certificates
- Audit trail for completion verification

### Security Measures
- Password hashing (bcrypt)
- JWT token authentication
- Input validation and sanitization
- Rate limiting on quiz submissions
- Certificate verification system

### Data Validation
- Email format validation
- Age verification (18+ for course)
- Time spent validation (prevent cheating)
- Quiz answer validation
- Certificate ID generation and verification

## Testing Requirements

### Backend Testing
- User registration/authentication flow
- Course progress tracking accuracy
- Quiz scoring algorithms
- Certificate generation and verification
- Time tracking validation

### Integration Testing
- Frontend-backend API communication
- Authentication token handling
- Progress persistence across sessions
- Certificate download functionality
- Course completion workflow

This contract ensures a seamless transition from mock data to a full-stack application while maintaining all NYS PIRP compliance requirements.