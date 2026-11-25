<?php

use App\QuizController;
use Illuminate\Support\Facades\Route;

Route::get('/quiz', [QuizController::class, 'show']);
Route::post('/quiz', [QuizController::class, 'grade']);
