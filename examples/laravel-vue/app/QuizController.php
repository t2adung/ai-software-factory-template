<?php

namespace App;

use Illuminate\Http\JsonResponse;
use Illuminate\Http\Request;

final class QuizController
{
    public function show(Quiz $quiz): JsonResponse
    {
        return response()->json($quiz->question());
    }

    public function grade(Request $request, Quiz $quiz): JsonResponse
    {
        $choice = $request->input('choice');

        if (!in_array($choice, $quiz->question()['choices'], true)) {
            return response()->json(['error' => 'Select a listed answer.'], 422);
        }

        return response()->json(['correct' => $quiz->isCorrect($choice)]);
    }
}
