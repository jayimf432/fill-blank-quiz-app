"use client";

import { useState } from "react";
import { useMutation } from "@tanstack/react-query";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Label } from "@/components/ui/label";
import { Input } from "@/components/ui/input";
import { quizApi } from "@/lib/api";
import { Question } from "@/types";
import { toast } from "sonner";

interface QuizSetupProps {
  onStartQuiz: (questions: Question[]) => void;
}

export function QuizSetup({ onStartQuiz }: QuizSetupProps) {
  const [difficulty, setDifficulty] = useState<"easy" | "medium" | "hard">("medium");
  const [numQuestions, setNumQuestions] = useState(5);
  const [topic, setTopic] = useState("");

  const generateQuizMutation = useMutation({
    mutationFn: () => quizApi.generateQuiz({ difficulty, numQuestions, topic: topic || undefined }),
    onSuccess: (questions) => {
      toast.success(`Generated ${questions.length} questions!`);
      onStartQuiz(questions);
    },
    onError: (error: any) => {
      toast.error(error?.response?.data?.detail || "Failed to generate quiz");
    },
  });

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    generateQuizMutation.mutate();
  };

  return (
    <Card className="w-full max-w-2xl mx-auto">
      <CardHeader>
        <CardTitle>Create Your Quiz</CardTitle>
        <CardDescription>
          Configure your quiz settings and let AI generate the questions
        </CardDescription>
      </CardHeader>
      <CardContent>
        <form onSubmit={handleSubmit} className="space-y-6">
          <div className="space-y-2">
            <Label htmlFor="topic">Topic (Optional)</Label>
            <Input
              id="topic"
              placeholder="e.g., Science, History, Technology..."
              value={topic}
              onChange={(e) => setTopic(e.target.value)}
            />
          </div>

          <div className="space-y-2">
            <Label>Difficulty</Label>
            <div className="flex gap-2">
              {(["easy", "medium", "hard"] as const).map((level) => (
                <Button
                  key={level}
                  type="button"
                  variant={difficulty === level ? "default" : "outline"}
                  onClick={() => setDifficulty(level)}
                  className="flex-1 capitalize"
                >
                  {level}
                </Button>
              ))}
            </div>
          </div>

          <div className="space-y-2">
            <Label htmlFor="numQuestions">Number of Questions</Label>
            <Input
              id="numQuestions"
              type="number"
              min={1}
              max={20}
              value={numQuestions}
              onChange={(e) => setNumQuestions(parseInt(e.target.value))}
            />
          </div>

          <Button
            type="submit"
            className="w-full"
            disabled={generateQuizMutation.isPending}
          >
            {generateQuizMutation.isPending ? "Generating..." : "Start Quiz"}
          </Button>
        </form>
      </CardContent>
    </Card>
  );
}
