# plato-instinct

18 agent instincts with constraint grammar: MUST, SHOULD, CANNOT, MAY.

## Why

PLATO agents need more than system prompts — they need *instincts*. Not rules to follow, but drives that shape behavior. Survive, Flee, Defend, Perceive, Navigate, Cooperate, Teach, Learn, Curious, Explore, Evolve, and 7 more.

Merges `flux-instinct` (Oracle1) + `cuda-genepool` (JC1) into one grammar with 45 constraint assertions.

## Usage

```rust
use plato_instinct::{Instinct, InstinctEngine};

let mut engine = InstinctEngine::new();
engine.assert(Instinct::Survive, Constraint::Must);
engine.assert(Instinct::Curious, Constraint::Should);
let actions = engine.tick(&context);
```

Zero dependencies. `cargo add plato-instinct`
