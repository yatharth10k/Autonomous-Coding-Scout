---
name: create_skill
description: Create a new reusable skill from a user's workflow description.
---

# Create Skill

This skill creates a new reusable skill in the `skills/` directory.

## Workflow

1. Understand the user's requested workflow.

2. Before creating the new skill, locate the existing 'skills' directory in week_5/project.

3. Before creating the new skill, inspect one existing skill (for example `skills/commit/SKILL.md`) to follow the same structure and formatting.

4. Do not create a new top-level skills directory if one already exists.

5. Choose a short, descriptive skill name using lowercase letters and underscores.

6. Create a new folder:
   <skill_name>/
   in the located skills directory in week_5/project.

7. Create a file in this folder:
   <skill_name>/SKILL.md

8. Write valid YAML frontmatter containing:
   - name
   - description
   The frontmatter must exactly follow the format used by existing skills.

9. Write clear Markdown instructions that explain:
   - When the skill should be used.
   - The step-by-step workflow.
   - Any important rules or constraints.
   - Verification steps if appropriate.

10. Keep instructions concise, reusable, and focused on the workflow rather than a single task.

11. Verify that the skill file was created successfully using a read-only command.

12. Report the name of the created skill and its location.

## Rules

- Create exactly one skill at a time.
- Use descriptive names such as:
  - create_dockerfile
  - release_notes
  - code_review
  - open_issue
- Do not modify existing skills unless the user explicitly asks.
- Do not duplicate an existing skill. If a similar skill exists, update it only if requested.
- Skills should be generic and reusable across projects.
- Skills should rely on existing tools rather than assuming new capabilities.
This workflow is entirely local.
Use only:
- add_todos
- write_file
- edit_file
- list_files
- read_file
- run_command

Do not use GitHub MCP tools.

The generated skill should be self-contained. Another model should be able to load only this SKILL.md and successfully follow the workflow without additional explanation.