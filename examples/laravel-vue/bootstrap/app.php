<?php

use Illuminate\Foundation\Application;

$app = Application::configure(basePath: dirname(__DIR__))
    ->withRouting(api: __DIR__.'/../routes/api.php')
    ->withMiddleware(static function (): void {})
    ->withExceptions(static function (): void {})
    ->create();

return $app;
