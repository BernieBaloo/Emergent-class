from typing import List, Dict, Any
from pydantic import BaseModel

class QuizQuestion(BaseModel):
    id: int
    question: str
    options: List[str]
    correctAnswer: int
    explanation: str

class CourseSection(BaseModel):
    title: str
    content: str

class CourseContent(BaseModel):
    sections: List[CourseSection]

class Quiz(BaseModel):
    questions: List[QuizQuestion]

class CourseModule(BaseModel):
    id: int
    title: str
    duration: int  # minutes
    completed: bool = False
    timeSpent: int = 0
    required: bool = True
    content: CourseContent
    quiz: Quiz

class FinalExam(BaseModel):
    title: str
    duration: int
    passingScore: int
    questions: List[QuizQuestion]

class CourseRequirements(BaseModel):
    minimumTime: int  # minutes
    totalModules: int
    passingScore: int
    pointReduction: int
    insuranceDiscount: int
    discountDuration: int  # years
    certification: Dict[str, str]

class CourseData(BaseModel):
    modules: List[CourseModule]
    finalExam: FinalExam
    requirements: CourseRequirements