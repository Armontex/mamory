Почти так, но важная поправка: я бы не делал отдельный шаг «LLM сначала строит связи, потом из связей как-то рождается KnowledgeCandidate».

Лучше:

```text
ObservationEmbedding
    ↓ similarity search
ConsolidationBatch
    ↓ LLM
KnowledgeCandidate + proposed evidence relations
    ↓ deterministic policy
Knowledge + accepted EvidenceRelations
```

То есть кандидат и предлагаемые связи рождаются одновременно.

### 1. Embedding worker

Берёт observations без актуального embedding:

```text
Observation
    id
    content
    context
```

Создаёт:

```text
ObservationEmbedding
    observation_id
    model
    vector
    content_hash
    created_at
```

`content_hash + model` позволяют понять, актуален ли вектор.

### 2. Consolidation worker

Выбирает seed observation и через vector search находит:

- похожие observations;
- отдельно — похожие существующие Knowledge.

Я бы не называл это постоянным `Cluster`. Лучше `ConsolidationBatch` или `ConsolidationContext`:

```python
ConsolidationBatch(
    seed_observation_id=...,
    observation_ids=(...),
    knowledge_ids=(...),
)
```

Это временный рабочий набор. При другой embedding-модели или threshold его состав изменится.

Observations и Knowledge лучше не смешивать в одном кластере:

```text
similar observations → доказательства паттерна
similar knowledge    → возможные цели для update/contradict
```

В будущем у `Knowledge` будет собственный `KnowledgeEmbedding`.

### 3. Что получает LLM

Пример входа:

```text
Observations:
1. "Пиши короче"
2. "Слишком много объяснений"
3. "Давай только главное"

Existing Knowledge:
- ничего похожего нет
```

LLM возвращает структурированный результат:

```python
KnowledgeCandidate(
    action=CandidateAction.CREATE,
    kind=KnowledgeKind.PREFERENCE,
    proposed_content="Пользователь предпочитает краткие ответы",
    target_knowledge_id=None,
    evidence=(
        CandidateEvidence(
            observation_id=obs_1,
            relation=EvidenceRelationType.SUPPORTS,
        ),
        CandidateEvidence(
            observation_id=obs_2,
            relation=EvidenceRelationType.SUPPORTS,
        ),
        CandidateEvidence(
            observation_id=obs_3,
            relation=EvidenceRelationType.SUPPORTS,
        ),
    ),
)
```

Вот здесь и рождается `KnowledgeCandidate`: это структурированный вывод LLM по рабочему набору observations и существующих knowledge.

### 4. Возможные действия candidate

```text
CREATE       создать новое Knowledge
SUPPORT      добавить evidence существующему Knowledge
REFINE       создать уточнённую версию Knowledge
CONTRADICT   зарегистрировать противоречие
SUPERSEDE    заменить старое Knowledge новой версией
IGNORE       observations не содержат полезной памяти
```

Например, если Knowledge уже существует:

```text
Knowledge:
"Пользователь всегда хочет короткие ответы"

New Observation:
"Архитектурные решения объясняй подробно"
```

LLM может предложить:

```python
KnowledgeCandidate(
    action=CandidateAction.REFINE,
    target_knowledge_id=old_knowledge.id,
    proposed_content=(
        "Пользователь предпочитает краткие ответы, "
        "но архитектурные решения следует объяснять подробно"
    ),
    evidence=(...),
)
```

### 5. Что происходит после LLM

LLM ничего напрямую не меняет. Candidate проходит обычную детерминированную политику:

```text
валидный ли JSON
существуют ли observation_id
соответствует ли action наличию target
не повторяет ли candidate существующее Knowledge
достаточно ли evidence
не устарел ли target Knowledge
```

После этого транзакционно:

#### CREATE

```text
создать Knowledge
создать Observation --supports--> Knowledge
пометить candidate accepted
```

#### SUPPORT

```text
Knowledge не менять
добавить новое evidence
```

#### REFINE

```text
создать новую revision Knowledge
старую revision оставить в истории
перенести/сохранить provenance
добавить evidence нового observation
```

#### CONTRADICT

```text
Knowledge сразу не удалять
добавить Observation --contradicts--> Knowledge
оставить конфликт для следующей консолидации
```

#### SUPERSEDE

```text
создать новую revision
старую пометить superseded
связать revisions
```

После изменения Knowledge отдельный worker строит `KnowledgeEmbedding`, чтобы новое знание участвовало в retrieval.

### 6. Что такое «устоявшаяся память»

Не просто большой кластер и не много связей.

Устоявшееся Knowledge — это знание, которое:

- имеет достаточно независимых supporting observations;
- не имеет необработанных сильных противоречий;
- прошло deterministic policy;
- имеет понятный provenance;
- активно в текущей revision.

При этом явная директива пользователя:

```text
"Всегда отвечай мне по-русски"
```

может стать Knowledge сразу после одной observation — ждать кластер бессмысленно.

А слабое предположение:

```text
"Возможно, пользователь любит SQLAlchemy"
```

не должно становиться памятью даже после одного очень похожего соседа.

### Relation-first или candidate-first

Есть три варианта:

1. Сначала построить полный граф relations между observations, затем искать паттерны — дорого, сложно и много ложных связей.
2. Vector cluster → LLM сразу предлагает Candidate + evidence relations — рекомендую.
3. Только правила без LLM — дёшево, но нормально работает лишь для явных директив.

Для MAMORY я бы выбрал второй вариант, а явные директивы обрабатывал быстрым детерминированным путём.

Минимальные сущности тогда:

```text
Observation
ObservationEmbedding

KnowledgeCandidate
CandidateEvidence

Knowledge
KnowledgeRevision
EvidenceRelation

KnowledgeEmbedding
```

Ключевое решение для следующего шага: сохраняем ли `KnowledgeCandidate` в SQLite со статусами `pending/accepted/rejected`, или он существует только внутри worker и сразу применяется? Я рекомендую сохранять — тогда любую появившуюся память можно объяснить и переиграть после изменения политики.
