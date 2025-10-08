"use client";

import { useState } from "react";
import { QuizSetup } from "@/components/quiz/QuizSetup";
import { QuizGame } from "@/components/quiz/QuizGame";
import { QuizResults } from "@/components/quiz/QuizResults";
import { Question, QuizResult } from "@/types";

export default function Home() {
  const [stage, setStage] = useState<"setup" | "playing" | "results">("setup");
  const [questions, setQuestions] = useState<Question[]>([]);
  const [results, setResults] = useState<QuizResult | null>(null);

  const handleStartQuiz = (generatedQuestions: Question[]) => {
    setQuestions(generatedQuestions);
    setStage("playing");
  };

  const handleQuizComplete = (quizResults: QuizResult) => {
    setResults(quizResults);
    setStage("results");
  };

  const handleReset = () => {
    setStage("setup");
    setQuestions([]);
    setResults(null);
  };

  return (
    <main className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 dark:from-gray-900 dark:to-gray-800 py-12 px-4">
      <div className="max-w-4xl mx-auto">
        <div className="text-center mb-8">
          <h1 className="text-4xl font-bold text-gray-900 dark:text-white mb-2">
            Fill-in-the-Blank Quiz
          </h1>
          <p className="text-gray-600 dark:text-gray-400">
            AI-powered quiz generation with BERT validation
          </p>
        </div>

        {stage === "setup" && <QuizSetup onStartQuiz={handleStartQuiz} />}
        {stage === "playing" && (
          <QuizGame questions={questions} onComplete={handleQuizComplete} />
        )}
        {stage === "results" && results && (
          <QuizResults results={results} onReset={handleReset} />
        )}
      </div>
    </main>
  );
}
