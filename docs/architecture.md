# Архитектура

## MVP

```mermaid
flowchart LR
      O[Observation] --> K[Knowledge]
      O2[Observation] --> K

      K --> F[Fact]
      K --> R[Rule]
      K --> E[Experience]

      E --> S[Skill candidate]
      R --> S
      S --> SK[Skill]

      F --> C[Injected context]
      R --> C
      E --> C
      SK --> A[Agent action]
```
