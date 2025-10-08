"use client";

import { useState, useEffect } from "react";
import { useMutation } from "@tanstack/react-query";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { quizApi } from "@/lib/api";
import { Question, QuizAnswer, QuizResult } from "@/types";
import { toast } from "sonner";

interface QuizGameProps {
  questions: Question[];
  onComplete: (result: QuizResult) => void;
}

export function QuizGame({ questions, onComplete }: QuizGameProps) {
  const [currentIndex, setCurrentIndex] = useState(0);
  const [userAnswer, setUserAnswer] = useState("");
  const [answers, setAnswers] = useState<QuizAnswer[]>([]);
  const [startTime] = useState(Date.now());

  const currentQuestion = questions[currentIndex];

  const validateMutation = useMutation({
    mutationFn: (answer: string) =>
      quizApi.validateAnswer(currentQuestion.question, answer),
    onSuccess: (predictions) => {
      // Check if user's answer matches any of BERT's top predictions
      const isCorrect = predictions.some(
        (p) => p.token.toLowerCase() === userAnswer.toLowerCase()
      );

      const newAnswer: QuizAnswer = {
        questionId: currentQuestion.id,
        userAnswer,
        isCorrect,
        predictions,
      };

      setAnswers([...answers, newAnswer]);

      if (currentIndex < questions.length - 1) {
        setCurrentIndex(currentIndex + 1);
        setUserAnswer("");
      } else {
        const timeTaken = Math.floor((Date.now() - startTime) / 1000);
        const score = [...answers, newAnswer].filter((a) => a.isCorrect).length;

        onComplete({
          score,
          totalQuestions: questions.length,
          answers: [...answers, newAnswer],
          timeTaken,
        });
      }
    },
    onError: () => {
      toast.error("Failed to validate answer");
    },
  });

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!userAnswer.trim()) {
      toast.error("Please enter an answer");
      return;
    }
    validateMutation.mutate(userAnswer.trim());
  };

  const progress = ((currentIndex + 1) / questions.length) * 100;

  return (
    <Card className="w-full max-w-2xl mx-auto">
      <CardHeader>
        <div className="flex justify-between items-center">
          <CardTitle>
            Question {currentIndex + 1} of {questions.length}
          </CardTitle>
          <span className="text-sm text-muted-foreground capitalize">
            {currentQuestion.difficulty}
          </span>
        </div>
        <div className="w-full bg-secondary rounded-full h-2 mt-2">
          <div
            className="bg-primary h-2 rounded-full transition-all duration-300"
            style={{ width: `${progress}%` }}
          />
        </div>
      </CardHeader>
      <CardContent>
        <form onSubmit={handleSubmit} className="space-y-6">
          <div className="bg-secondary/50 p-6 rounded-lg">
            <p className="text-lg leading-relaxed">
              {currentQuestion.question.split("___").map((part, i, arr) => (
                <span key={i}>
                  {part}
                  {i < arr.length - 1 && (
                    <span className="inline-block w-32 border-b-2 border-primary mx-2" />
                  )}
                </span>
              ))}
            </p>
          </div>

          <div className="space-y-4">
            <Input
              placeholder="Type your answer here..."
              value={userAnswer}
              onChange={(e) => setUserAnswer(e.target.value)}
              disabled={validateMutation.isPending}
              autoFocus
              className="text-lg"
            />

            <Button
              type="submit"
              className="w-full"
              disabled={validateMutation.isPending || !userAnswer.trim()}
            >
              {validateMutation.isPending ? "Checking..." : "Submit Answer"}
            </Button>
          </div>
        </form>
      </CardContent>
    </Card>
  );
}
