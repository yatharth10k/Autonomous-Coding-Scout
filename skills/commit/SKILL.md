---
name: commit
description: >
  Run the project's verification, stage the relevant changes, and create a
  conventional commit. Use when the user asks to commit, save work, or wrap up
  changes. Do not push unless explicitly requested.
---

# Commit Workflow

Follow these steps in order:

1. Determine an appropriate verification command for the project.
   - If the project has tests, run them.
   - If no tests exist, perform a reasonable verification.

2. If verification fails:
   - Stop immediately.
   - Explain the failure to the user.
   - Do not continue with the commit.

3. Review the current repository state.
   - Run `git status`.
   - Review the staged and unstaged changes if needed.

4. Stage only the files relevant to the user's request.
   - Avoid staging unrelated files.
   - Ask before staging every modified file with commands like `git add -A`.

5. Write a concise Conventional Commit message.

   Format:

   ```
   type(scope): summary
   ```

   Examples:

   ```
   feat(agent): add skills loader
   fix(exec): improve command classification
   docs(readme): update project documentation
   ```

6. Show the user:
   - The files that will be committed.
   - The proposed commit message.

7. Wait for the user's approval before creating the commit.

8. After approval:
   - Run the commit.
   - Report whether it succeeded.
   - Summarize what was committed.

## Important

- Never push to a remote repository unless the user explicitly asks.
- Never bypass failed verification.
- Never include unrelated files in the commit.