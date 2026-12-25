# Terminology within a context

Consider each business context separately. For example, a project may describe Ordering and Billing in separate glossaries under `src/ordering/` and `src/billing/`. These are illustrative project locations. Use the language supplied for the current task.

## Challenge against the glossary

When the user uses a term that conflicts with the existing language in `GLOSSARY.md`, explain the conflict. "Your glossary defines 'cancellation' as X, but you seem to mean Y. Which is it?"

## Sharpen fuzzy language

When the user uses vague or overloaded terms, propose a precise canonical term. "You're saying 'account': do you mean the Customer or the User? Those are different things."

## Qualify generic nouns

When a generic noun (action, event, status, type) would mean two things in one context, **qualify** it with the concept that owns it: **Message Action** instead of **Action**. Across contexts, leave it bare: the context already **qualifies** it.

## Discuss concrete scenarios

When domain relationships are being discussed, stress-test them with specific scenarios. Invent scenarios that probe edge cases and force the user to be precise about the boundaries between concepts.

## Cross-reference with code

When the user states how something works, check whether available code agrees. If you find a contradiction, surface it: "Your code cancels entire Orders, but you just said partial cancellation is possible. Which is right?"

## Propose the term

Show the proposed wording using the [glossary format](glossary-format.md). Keep implementation choices outside the definition. Follow the public entry for scope and authority.
