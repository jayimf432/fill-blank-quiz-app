"use client";

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { QuizResult } from "@/types";
import { formatTime, calculateAccuracy } from "@/lib/utils";
import { CheckCircle2, XCircle } from "lucide-react";

interface QuizResultsProps {
  results: QuizResult;
  onReset: () => void;
}

export function QuizResults({ results, onReset }: QuizResultsProps) {
  const accuracy = calculateAccuracy(results.score, results.totalQuestions);

  return (
    <div className="space-y-6">
      <Card className="w-full max-w-2xl mx-auto">
        <CardHeader>
          <CardTitle className="text-center">Quiz Complete!</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="space-y-6">
            <div className="grid grid-cols-3 gap-4 text-center">
              <div className="bg-secondary/50 p-4 rounded-lg">
                <p className="text-2xl font-bold text-primary">
                  {results.score}/{results.totalQuestions}
                </p>
                <p className="text-sm text-muted-foreground">Score</p>
              </div>
              <div className="bg-secondary/50 p-4 rounded-lg">
                <p className="text-2xl font-bold text-primary">{accuracy}%</p>
                <p className="text-sm text-muted-foreground">Accuracy</p>
              </div>
              <div className="bg-secondary/50 p-4 rounded-lg">
                <p className="text-2xl font-bold text-primary">
                  {formatTime(results.timeTaken)}
                </p>
                <p className="text-sm text-muted-foreground">Time</p>
              </div>
            </div>

            <Button onClick={onReset} className="w-full">
              Take Another Quiz
            </Button>
          </div>
        </CardContent>
      </Card>

      <Card className="w-full max-w-2xl mx-auto">
        <CardHeader>
          <CardTitle>Answer Review</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            {results.answers.map((answer, index) => (
              <div
                key={answer.questionId}
                className={`p-4 rounded-lg border-2 ${
                  answer.isCorrect
                    ? "border-green-500 bg-green-50 dark:bg-green-950/20"
                    : "border-red-500 bg-red-50 dark:bg-red-950/20"
                }`}
              >
                <div className="flex items-start gap-3">
                  {answer.isCorrect ? (
                    <CheckCircle2 className="w-5 h-5 text-green-600 mt-0.5 flex-shrink-0" />
                  ) : (
                    <XCircle className="w-5 h-5 text-red-600 mt-0.5 flex-shrink-0" />
                  )}
                  <div className="flex-1 space-y-2">
                    <p className="font-medium">Question {index + 1}</p>
                    <p className="text-sm">
                      Your answer:{" "}
                      <span className="font-semibold">{answer.userAnswer}</span>
                    </p>
                    {!answer.isCorrect && answer.predictions.length > 0 && (
                      <div className="text-sm">
                        <p className="text-muted-foreground">
                          BERT's top predictions:
                        </p>
                        <div className="flex flex-wrap gap-2 mt-1">
                          {answer.predictions.slice(0, 3).map((pred, i) => (
                            <span
                              key={i}
                              className="px-2 py-1 bg-background rounded text-xs"
                            >
                              {pred.token} ({Math.round(pred.score * 100)}%)
                            </span>
                          ))}
                        </div>
                      </div>
                    )}
                  </div>
                </div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
