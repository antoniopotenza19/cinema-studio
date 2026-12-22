# Lessons

Mistakes already paid for once. Read them before a new project, and add to them after each one.

Keep three levels apart: **general rules** live here, **project preferences** live in the project's `PREFERENCES.md`, and **one-off fixes** stay in the QA report. A project preference becomes a general rule only when it has come back on a different project.

## Story

- **A beautiful shot with no reason is a screensaver.** Write what the subject is doing and why the viewer is being shown it before opening Blender.

## Blender

- **The default cube gets into the shot.** Start from an empty scene.
- **Objects float.** A cube once hovered 35 cm above the floor because it was placed next to its base, not on it. Compute the contact height from the dimensions.
- **Dark metal looks black.** Give the world a neutral color or an HDRI before you judge the material.
- **PowerShell can kill a render.** Piping Blender's output into `Select-Object -First` stops the process. Write the log to a file.

## Video models

- **Conflicting references move objects.** Two photos with a phone in different places produced a phone that changed sides between shots. Keep one layout, and anchor the object to two fixed landmarks in the prompt.
- **"Stops just before touching" is not reliable.** Slow or freeze the moment in the edit, or accept the contact.
- **Lip-sync does not follow late changes.** Freeze the line first, and write "only [person] speaks".
- **Large text may come out readable; small text will not.** Composite real screens.
- **Shots drift apart.** Use the last approved frame as the reference for the next shot, and repeat faces, clothes, light and object positions.

## Add a lesson

```markdown
- **What went wrong, in a few words.** What happened, once, concretely. The rule that prevents it. How to check it. (date)
```

Correct or delete a lesson that turns out to be wrong. Do not add a second one that contradicts it.
