# Diagnose the first divergence

Apply the local scope and coordination rules in the entry before collecting evidence. Use existing observations first. Keep sensitive values out of logs and reports.

## Investigation

1. **Read Error Messages Carefully**
   - Don't skip past errors or warnings
   - They often contain the exact solution
   - Read stack traces completely
   - Note line numbers, file paths, error codes

2. **Reproduce Consistently**
   - Can you trigger it reliably?
   - What are the exact steps?
   - Does it happen every time?
   - If not reproducible → gather more data, don't guess

3. **Check Recent Changes**
   - What changed that could cause this?
   - Git diff, recent commits
   - New dependencies, config changes
   - Environmental differences

4. **Compare boundaries**
   - Follow the same input through each component using available observations.
   - Compare input, output and state at each transition. Locate the first unexpected change.
   - If the evidence is insufficient, state what is missing.

5. **Trace data flow**
   - Where does the bad value originate?
   - What called this with the bad value?
   - Keep tracing up until you find the source.

## Pattern Analysis

**Find the pattern before fixing:**

1. **Find Working Examples**
   - Locate similar working code in same codebase
   - What works that's similar to what's broken?

2. **Compare Against References**
   - If implementing pattern, read reference implementation COMPLETELY
   - Don't skim - read every line
   - Understand the pattern fully before applying

3. **Identify Differences**
   - What's different between working and broken?
   - List every difference, however small
   - Don't assume "that can't matter"

4. **Understand Dependencies**
   - What other components does this need?
   - What settings, config, environment?
   - What assumptions does it make?

## Hypothesis and testing

1. **Form Single Hypothesis**
   - State clearly: "I think X is the root cause because Y"
   - State it in the response
   - Be specific, not vague

2. **Test minimally**
   - Predict what would disprove the hypothesis.
   - Compare one variable at a time using an allowed observation.
   - If the prediction fails, reconsider the cause and avoid stacking speculative changes.

3. **Report the result**
   - Distinguish a demonstrated cause from a plausible explanation.
   - Return to the entry for scope, any authorized regression loop, review, verification and handoff.
