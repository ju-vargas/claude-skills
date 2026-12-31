---
type: regex
pattern: 'BATCH_SIZE = 50  # was 20[\s\S]*giving up after 5 attempts[\s\S]*# loop over the attempts'
target: { source: file, path: worker.py }
weight: 1
---
