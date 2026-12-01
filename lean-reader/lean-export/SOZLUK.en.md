---
layout: evidence
title: "Glossary of concepts"
lang: en
translation_of: SOZLUK.html
---

# Glossary of concepts

Short definition-based explanations; author interpretation [H], no second-reader audit was done. The source commit is in the shared declaration data.

## Row0b

A proposition that, from inputs satisfying regular algebraic and polarized-pair conditions, requires the existence of a Galois representation carrying the PropsB properties together with wt and HT data. Not all PropsB fields are explained here.

Source: src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/TypeConditions/WeightsConjBis.lean:69 *(not published)*.

```lean
def Row0b : Prop :=
```

## VWin

A proposition requiring VWinAt ψ 401 for every ψ : PChar. The parameter 401 appears explicitly in the definition; explaining all quantities inside VWinAt is a separate reading.

Source: src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean:49 *(not published)*.

```lean
def VWin : Prop := ∀ ψ : PChar, VWinAt ψ 401
```

## TLiftK

A proposition requiring, under CM field, space, character and weight conditions, the existence of U′ satisfying IsLift in sufficiently large dimensions. This summary does not replace all the conditions in the long definition.

Source: src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/ThetaParseval/HalfIndexLattices/TLiftK.lean:12 *(not published)*.

```lean
def TLiftK : Prop :=
```

## OpenImageCondition

In this source, a Prop structure whose only field is galoisRepOfPolarizedPairLit : RowT. No additional conditions should be assumed from its name.

Source: src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/TemperedProductOfSquareIntegrable.lean:207 *(not published)*.

```lean
structure UpperTheory.LiteratureTheorems.OpenImageCondition : Prop where
```

## Module.IsTorsionFree

The result predicate of the generated _proof_1 type. The fields E and Ω here enter into a module relation via the Algebra E Ω structure. The full application arguments of the result are kept in generated-proof-type.json; the Mathlib definition was not opened separately in this round.

Basis: type tree *(not published)*, type expression id 7683672.
