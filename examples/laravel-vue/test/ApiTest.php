<?php

use Illuminate\Contracts\Http\Kernel;
use Illuminate\Http\Request;
use PHPUnit\Framework\TestCase;

final class ApiTest extends TestCase
{
    public function testShowsQuestionAndGradesOnlyListedIntegers(): void
    {
        $app = require __DIR__.'/../bootstrap/app.php';
        $kernel = $app->make(Kernel::class);
        try {
            foreach ([
                ['GET', [], 200, ['prompt' => 'Which number is prime?', 'choices' => [4, 7, 9]]],
                ['POST', ['choice' => 7], 200, ['correct' => true]],
                ['POST', ['choice' => 9], 200, ['correct' => false]],
                ['POST', ['choice' => '7'], 422, ['error' => 'Select a listed answer.']],
            ] as [$method, $body, $status, $expected]) {
                $request = Request::create('/api/quiz', $method, [], [], [], [
                    'HTTP_ACCEPT' => 'application/json',
                    'CONTENT_TYPE' => 'application/json',
                ], json_encode($body));
                $response = $kernel->handle($request);
                $kernel->terminate($request, $response);
                self::assertSame($status, $response->getStatusCode());
                self::assertSame($expected, json_decode($response->getContent(), true));
            }
        } finally {
            restore_error_handler();
            restore_exception_handler();
        }
    }
}
