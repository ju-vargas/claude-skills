/**
 * Counts the absence streaks of a student. A streak is a run of two or more
 * absences on consecutive school days, and a longer run still counts as one.
 * The school calls the family once per streak. Without records, returns 0.
 *
 * @param {boolean[] | null} absences one entry per school day, true = absent
 */
export function countAbsenceStreaks(absences) {
  if (!absences) return 0

  let run = 0
  let streaks = 0
  for (const absent of absences) {
    if (absent) {
      run++
      if (run === 2) streaks++
    } else {
      run = 0
    }
  }
  return streaks
}
