# One regression loop

Check that the earlier failing command, relevant code including local edits, inputs, configuration, tools and environment demonstrably match. Reuse a reliable matching failure once. If stale or incomplete, revalidate the smallest safe failing case. Establish the intended failure before editing.

Make one focused correction. Run the regression check against the changed state and check adjacent valid behavior. If it fails, return to the evidence. Verification and review use these results without starting a second loop. Never weaken a check to obtain a pass.
