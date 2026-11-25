<?php

namespace App;

final class Quiz
{
    public function question(): array
    {
        return [
            'prompt' => 'Which number is prime?',
            'choices' => [4, 7, 9],
        ];
    }

    public function isCorrect(int $choice): bool
    {
        return $choice === 7;
    }
}
