import { test } from 'node:test'
import assert from 'node:assert/strict'
import { countAbsenceStreaks } from '../src/streaks.js'

test('returns 0 without records', () => {
  assert.equal(countAbsenceStreaks(null), 0)
  assert.equal(countAbsenceStreaks([]), 0)
})

test('a single absence is not a streak', () => {
  assert.equal(countAbsenceStreaks([false, true, false]), 0)
})

test('counts two consecutive absences as one streak', () => {
  assert.equal(countAbsenceStreaks([false, true, true, false]), 1)
})
