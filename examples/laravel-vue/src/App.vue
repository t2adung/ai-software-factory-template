<script setup>
import { onMounted, ref } from 'vue';

const question = ref(null);
const choice = ref(null);
const status = ref('Loading question…');
const busy = ref(false);

onMounted(async () => {
  try {
    const response = await fetch('/api/quiz');
    if (!response.ok) throw new Error('Question unavailable');
    question.value = await response.json();
    status.value = '';
  } catch {
    status.value = 'Could not load the question. Reload to try again.';
  }
});

async function grade() {
  busy.value = true;
  status.value = 'Checking answer…';
  try {
    const response = await fetch('/api/quiz', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify({ choice: choice.value }),
    });
    if (!response.ok) throw new Error('Grading unavailable');
    const result = await response.json();
    status.value = result.correct ? 'Correct!' : 'Try another answer.';
  } catch {
    status.value = 'Could not grade your answer. Try again.';
  } finally {
    busy.value = false;
  }
}
</script>

<template>
  <main>
    <h1>Prime number quiz</h1>
    <form v-if="question" @submit.prevent="grade">
      <fieldset :disabled="busy">
        <legend>{{ question.prompt }}</legend>
        <label v-for="answer in question.choices" :key="answer">
          <input v-model="choice" type="radio" name="answer" :value="answer"
            @change="status = ''">
          {{ answer }}
        </label>
      </fieldset>
      <button :disabled="busy || choice === null">Check answer</button>
    </form>
    <p role="status">{{ status }}</p>
  </main>
</template>
