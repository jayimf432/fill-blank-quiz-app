export interface Question {
  id: string;
  question: string;
  answer: string;
  difficulty: "easy" | "medium" | "hard";
}

export interface QuizConfig {
  difficulty: "easy" | "medium" | "hard";
  numQuestions: number;
  topic?: string;
}

export interface PredictionResult {
  token: string;
  score: number;
}

export interface QuizAnswer {
  questionId: string;
  userAnswer: string;
  isCorrect: boolean;
  predictions: PredictionResult[];
}

export interface QuizResult {
  score: number;
  totalQuestions: number;
  answers: QuizAnswer[];
  timeTaken: number;
}

export interface User {
  id: string;
  email: string;
  name?: string;
  createdAt: string;
}

export interface QuizHistory {
  id: string;
  userId: string;
  score: number;
  totalQuestions: number;
  difficulty: string;
  createdAt: string;
}
