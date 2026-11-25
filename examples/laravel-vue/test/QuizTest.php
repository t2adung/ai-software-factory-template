<?php

use App\Quiz;
use PHPUnit\Framework\TestCase;

final class QuizTest extends TestCase
{
    public function testGradesCorrectAndIncorrectChoices(): void
    {
        $quiz = new Quiz();
        self::assertContains(7, $quiz->question()['choices']);
        self::assertTrue($quiz->isCorrect(7));
        self::assertFalse($quiz->isCorrect(4));
    }
}
